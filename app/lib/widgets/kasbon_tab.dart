import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import '../data/app_database.dart';
import '../domain/kasbon_service.dart';
import '../domain/store_checkout_service.dart';
import '../theme/pos_theme.dart';
import 'kasbon_list_sections.dart';
import 'pos_state_view.dart';
import 'quick_customer_dialog.dart';
import 'receipt_preview_sheet.dart';

part 'kasbon_sheets.dart';

/// Layar Kasbon Pelanggan: strip ringkasan tagihan aktif, daftar ledger pelanggan
/// dengan pagination (3/hal), filter aktivitas kasbon harian, dan pelunasan cicil/lunas.
class KasbonTab extends StatelessWidget {
  final List<CustomerKasbonSummary> summaries;
  final int totalActiveKasbon;
  final List<BalanceSource> balanceSources;
  final KasbonService kasbonService;
  final Future<void> Function() onUpdated;

  const KasbonTab({
    super.key,
    required this.summaries,
    required this.totalActiveKasbon,
    required this.balanceSources,
    required this.kasbonService,
    required this.onUpdated,
  });

  Future<void> _addCustomerDialog(BuildContext context) async {
    final created = await QuickCustomerDialog.show(
      context,
      kasbonService: kasbonService,
      title: 'Tambah Pelanggan',
    );
    if (created != null) {
      await onUpdated();
    }
  }

  Future<void> _openCustomerDetail(
    BuildContext context,
    CustomerKasbonSummary summary,
  ) async {
    await showPosModalSheet<void>(
      context: context,
      maxHeightFactor: PosModalHeights.compact,
      builder: (_) => _CustomerDetailSheet(
        summary: summary,
        kasbonService: kasbonService,
        onPayEntry: (entry) => _openPaymentSheet(context, entry),
      ),
    );
  }

  Future<void> _openPaymentSheet(
    BuildContext context,
    KasbonEntry entry,
  ) async {
    final result = await showPosModalSheet<KasbonPaymentResult>(
      context: context,
      maxHeightFactor: PosModalHeights.compact,
      builder: (_) => _KasbonPaymentSheet(
        entry: entry,
        balanceSources: balanceSources,
        kasbonService: kasbonService,
      ),
    );

    if (result != null) {
      await onUpdated();
      if (context.mounted) {
        final msg = result.isFullyPaid
            ? 'Kasbon lunas (${formatRupiah(result.paidAmount)}).'
            : 'Cicilan ${formatRupiah(result.paidAmount)} tersimpan. Sisa ${formatRupiah(result.remainingAfter)}.';
        ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(msg)));
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    if (summaries.isEmpty) {
      return PosStateView(
        state: PosViewState.empty,
        emptyTitle: 'Belum ada data Pelanggan',
        emptySubtitle: 'Tambahkan pelanggan untuk mulai mencatat Kasbon.',
        emptyActionLabel: 'Tambah Pelanggan',
        onEmptyAction: () => _addCustomerDialog(context),
        child: const SizedBox.shrink(),
      );
    }

    return ListView(
      padding: const EdgeInsets.only(bottom: 24),
      children: [
        Container(
          margin: const EdgeInsets.fromLTRB(16, 12, 16, 4),
          padding: const EdgeInsets.all(16),
          decoration: BoxDecoration(
            color: PosColors.kasbonSoft,
            borderRadius: BorderRadius.circular(PosRadii.card),
            border: Border.all(color: PosColors.kasbon, width: 1.2),
            boxShadow: PosShadows.card,
          ),
          child: Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            children: [
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Row(
                      children: [
                        const Icon(
                          Icons.account_balance_wallet_outlined,
                          size: 18,
                          color: PosColors.kasbonText,
                        ),
                        const SizedBox(width: 6),
                        Text(
                          'Total Kasbon Aktif',
                          style:
                              Theme.of(context).textTheme.titleMedium?.copyWith(
                                    color: PosColors.kasbonText,
                                  ),
                        ),
                      ],
                    ),
                    const SizedBox(height: 4),
                    Text(
                      formatRupiah(totalActiveKasbon),
                      key: const Key('kasbon-total-active'),
                      style: PosTheme.totalAmount.copyWith(
                        color: PosColors.kasbonText,
                      ),
                    ),
                  ],
                ),
              ),
              OutlinedButton.icon(
                key: const Key('kasbon-add-customer'),
                style: OutlinedButton.styleFrom(
                  backgroundColor: PosColors.surface,
                  foregroundColor: PosColors.kasbonText,
                  side: const BorderSide(color: PosColors.kasbon),
                ),
                onPressed: () => _addCustomerDialog(context),
                icon: const Icon(Icons.person_add_outlined, size: 18),
                label: const Text('Pelanggan'),
              ),
            ],
          ),
        ),
        KasbonPaginatedCustomersSection(
          summaries: summaries,
          pageSize: 3,
          onTapCustomer: (s) => _openCustomerDetail(context, s),
        ),
        KasbonDailyActivitySection(
          summaries: summaries,
          onTapCustomer: (s) => _openCustomerDetail(context, s),
        ),
      ],
    );
  }
}
