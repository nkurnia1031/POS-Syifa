import 'package:flutter/material.dart';
import '../theme/pos_theme.dart';

enum PosViewState { loading, empty, error, ready }

/// Menjamin setiap layar data memiliki state Loading, Empty, dan Error (DESIGN.md / R-27).
class PosStateView extends StatelessWidget {
  final PosViewState state;
  final Widget child;
  final String emptyTitle;
  final String emptySubtitle;
  final String? emptyActionLabel;
  final VoidCallback? onEmptyAction;
  final String errorMessage;
  final VoidCallback? onRetry;

  const PosStateView({
    super.key,
    required this.state,
    required this.child,
    this.emptyTitle = 'Belum ada data',
    this.emptySubtitle = 'Data akan tampil di sini setelah ditambahkan.',
    this.emptyActionLabel,
    this.onEmptyAction,
    this.errorMessage = 'Gagal memuat data lokal. Silakan coba lagi.',
    this.onRetry,
  });

  @override
  Widget build(BuildContext context) {
    switch (state) {
      case PosViewState.loading:
        return ListView.separated(
          padding: const EdgeInsets.all(16),
          itemCount: 4,
          separatorBuilder: (_, __) => const SizedBox(height: 12),
          itemBuilder: (_, __) => Container(
            height: 72,
            decoration: BoxDecoration(
              color: PosColors.surfaceMuted,
              borderRadius: BorderRadius.circular(PosRadii.card),
              border: Border.all(color: PosColors.border),
            ),
          ),
        );
      case PosViewState.empty:
        return Center(
          child: Padding(
            padding: const EdgeInsets.all(24),
            child: Container(
              padding: const EdgeInsets.all(20),
              decoration: BoxDecoration(
                color: PosColors.surface,
                borderRadius: BorderRadius.circular(PosRadii.card),
                border: Border.all(color: PosColors.border),
              ),
              child: Column(
                mainAxisSize: MainAxisSize.min,
                children: [
                  const Icon(
                    Icons.inbox_outlined,
                    size: 38,
                    color: PosColors.textSecondary,
                  ),
                  const SizedBox(height: 12),
                  Text(
                    emptyTitle,
                    style: Theme.of(context).textTheme.titleMedium,
                    textAlign: TextAlign.center,
                  ),
                  const SizedBox(height: 6),
                  Text(
                    emptySubtitle,
                    style: Theme.of(context).textTheme.bodyMedium,
                    textAlign: TextAlign.center,
                  ),
                  if (emptyActionLabel != null && onEmptyAction != null) ...[
                    const SizedBox(height: 16),
                    FilledButton(
                      onPressed: onEmptyAction,
                      child: Text(emptyActionLabel!),
                    ),
                  ],
                ],
              ),
            ),
          ),
        );
      case PosViewState.error:
        return Center(
          child: Padding(
            padding: const EdgeInsets.all(24),
            child: Container(
              padding: const EdgeInsets.all(20),
              decoration: BoxDecoration(
                color: PosColors.dangerSoft,
                borderRadius: BorderRadius.circular(PosRadii.card),
                border: Border.all(color: PosColors.danger.withAlpha(90)),
              ),
              child: Column(
                mainAxisSize: MainAxisSize.min,
                children: [
                  const Icon(
                    Icons.error_outline,
                    size: 36,
                    color: PosColors.danger,
                  ),
                  const SizedBox(height: 10),
                  Text(
                    errorMessage,
                    style: const TextStyle(
                      color: PosColors.dangerText,
                      fontWeight: FontWeight.w600,
                    ),
                    textAlign: TextAlign.center,
                  ),
                  if (onRetry != null) ...[
                    const SizedBox(height: 14),
                    FilledButton(
                      style: FilledButton.styleFrom(
                        backgroundColor: PosColors.danger,
                      ),
                      onPressed: onRetry,
                      child: const Text('Coba Lagi'),
                    ),
                  ],
                ],
              ),
            ),
          ),
        );
      case PosViewState.ready:
        return child;
    }
  }
}
