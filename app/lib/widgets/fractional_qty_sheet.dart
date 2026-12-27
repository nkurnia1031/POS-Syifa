import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import '../data/app_database.dart';
import '../theme/pos_theme.dart';
import 'product_thumbnail.dart';

class _FractionPreset {
  final String label;
  final double qty;
  final String keySuffix;

  const _FractionPreset({
    required this.label,
    required this.qty,
    required this.keySuffix,
  });
}

/// Bottom sheet Pilih Berat / Qty untuk produk bersatuan berat/curah (kg, liter)
/// dengan tombol cepat 1/4, 1/2, 3/4, 1 serta input desimal bebas dan preview subtotal live.
class FractionalQtySheet extends StatefulWidget {
  final CatalogProduct product;
  final double qtyAlreadyInCart;

  const FractionalQtySheet({
    super.key,
    required this.product,
    this.qtyAlreadyInCart = 0.0,
  });

  @override
  State<FractionalQtySheet> createState() => _FractionalQtySheetState();
}

class _FractionalQtySheetState extends State<FractionalQtySheet> {
  static const List<_FractionPreset> _presets = [
    _FractionPreset(label: '1/4', qty: 0.25, keySuffix: '0.25'),
    _FractionPreset(label: '1/2', qty: 0.5, keySuffix: '0.5'),
    _FractionPreset(label: '3/4', qty: 0.75, keySuffix: '0.75'),
    _FractionPreset(label: '1', qty: 1.0, keySuffix: '1.0'),
  ];

  late final TextEditingController _qtyController;
  double _selectedQty = 0.25;
  String? _errorText;

  double get _availableStock => widget.product.trackStock
      ? (widget.product.stockQty - widget.qtyAlreadyInCart).clamp(0.0, double.infinity)
      : double.infinity;

  int get _previewSubtotal => (widget.product.sellPrice * _selectedQty).round();

  @override
  void initState() {
    super.initState();
    _selectedQty = 0.25;
    _qtyController = TextEditingController(text: formatQty(_selectedQty));
  }

  @override
  void dispose() {
    _qtyController.dispose();
    super.dispose();
  }

  void _selectPreset(double qty) {
    setState(() {
      _selectedQty = qty;
      _qtyController.text = formatQty(qty);
      _errorText = _validateQty(qty);
    });
  }

  void _onQtyInputChanged(String raw) {
    final normalized = raw.trim().replaceAll(',', '.');
    final parsed = double.tryParse(normalized);
    setState(() {
      if (parsed == null || parsed <= 0) {
        _selectedQty = 0.0;
        _errorText = raw.trim().isEmpty
            ? 'Masukkan berat atau jumlah lebih dari 0.'
            : 'Format angka tidak valid (contoh: 0,25 atau 1,5).';
      } else {
        _selectedQty = parsed;
        _errorText = _validateQty(parsed);
      }
    });
  }

  String? _validateQty(double qty) {
    if (qty <= 0) {
      return 'Jumlah harus lebih dari 0 ${widget.product.unit}.';
    }
    if (widget.product.trackStock && qty > _availableStock + 1e-6) {
      return 'Melebihi stok tersedia (${formatQty(_availableStock)} ${widget.product.unit}).';
    }
    return null;
  }

  void _confirm() {
    final err = _validateQty(_selectedQty);
    if (err != null) {
      setState(() => _errorText = err);
      return;
    }
    Navigator.of(context).pop(_selectedQty);
  }

  @override
  Widget build(BuildContext context) {
    final p = widget.product;
    final unit = p.unit;
    final canSubmit = _selectedQty > 0 && _errorText == null;

    return SafeArea(
      child: SingleChildScrollView(
        padding: EdgeInsets.fromLTRB(
          16,
          16,
          16,
          MediaQuery.of(context).viewInsets.bottom + 20,
        ),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                Text(
                  'Pilih Berat / Qty',
                  style: Theme.of(context).textTheme.titleLarge,
                ),
                IconButton(
                  tooltip: 'Tutup',
                  onPressed: () => Navigator.of(context).pop(),
                  icon: const Icon(Icons.close),
                ),
              ],
            ),
            const SizedBox(height: 8),
            Container(
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(
                color: PosColors.canvas,
                borderRadius: BorderRadius.circular(PosRadii.card),
                border: Border.all(color: PosColors.border),
              ),
              child: Row(
                children: [
                  ProductThumbnail(
                    imagePath: p.imagePath,
                    category: p.category,
                    width: 52,
                    height: 52,
                    borderRadius: PosRadii.control,
                  ),
                  const SizedBox(width: 12),
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          p.name,
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                          style: Theme.of(context).textTheme.titleMedium,
                        ),
                        const SizedBox(height: 2),
                        Text(
                          '${formatRupiah(p.sellPrice)}/$unit',
                          style: PosTheme.tabularAmount.copyWith(
                            color: PosColors.primary,
                            fontSize: 15,
                            fontWeight: FontWeight.w800,
                          ),
                        ),
                        if (p.trackStock)
                          Text(
                            'Tersedia: ${formatQty(_availableStock)} $unit',
                            style: Theme.of(context).textTheme.bodyMedium,
                          ),
                      ],
                    ),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 14),
            Text(
              'Pilih Pecahan Cepat ($unit)',
              style: Theme.of(context).textTheme.titleMedium,
            ),
            const SizedBox(height: 8),
            Row(
              children: [
                for (var i = 0; i < _presets.length; i++) ...[
                  Expanded(
                    child: _buildPresetButton(_presets[i], unit),
                  ),
                  if (i < _presets.length - 1) const SizedBox(width: 8),
                ],
              ],
            ),
            const SizedBox(height: 14),
            TextField(
              key: const Key('fractional-qty-input'),
              controller: _qtyController,
              keyboardType:
                  const TextInputType.numberWithOptions(decimal: true),
              inputFormatters: [
                FilteringTextInputFormatter.allow(RegExp(r'[0-9.,]')),
              ],
              decoration: InputDecoration(
                labelText: 'Atau ketik jumlah ($unit)',
                hintText: 'Contoh: 0,35 atau 1,5',
                suffixText: unit,
              ),
              onChanged: _onQtyInputChanged,
            ),
            const SizedBox(height: 14),
            Container(
              key: const Key('fractional-qty-preview'),
              padding: const EdgeInsets.all(14),
              decoration: BoxDecoration(
                color: PosColors.surfaceMuted,
                borderRadius: BorderRadius.circular(PosRadii.card),
                border: Border.all(color: PosColors.border),
              ),
              child: Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          'Preview Subtotal',
                          style: Theme.of(context).textTheme.bodyMedium,
                        ),
                        const SizedBox(height: 2),
                        Text(
                          '${formatQty(_selectedQty)} $unit x ${formatRupiah(p.sellPrice)}',
                          style: PosTheme.tabularAmount.copyWith(
                            fontSize: 13,
                            color: PosColors.textSecondary,
                          ),
                        ),
                      ],
                    ),
                  ),
                  const SizedBox(width: 10),
                  Text(
                    formatRupiah(_previewSubtotal),
                    style: PosTheme.totalAmount.copyWith(
                      color: PosColors.primary,
                    ),
                  ),
                ],
              ),
            ),
            if (_errorText != null) ...[
              const SizedBox(height: 10),
              Text(
                _errorText!,
                style: const TextStyle(
                  color: PosColors.dangerText,
                  fontWeight: FontWeight.w600,
                ),
              ),
            ],
            const SizedBox(height: 16),
            FilledButton(
              key: const Key('fractional-qty-confirm'),
              onPressed: canSubmit ? _confirm : null,
              child: Text(
                'Tambah ke Keranjang (${formatRupiah(_previewSubtotal)})',
              ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildPresetButton(_FractionPreset preset, String unit) {
    final active = (_selectedQty - preset.qty).abs() < 1e-6;
    final disabled =
        widget.product.trackStock && preset.qty > _availableStock + 1e-6;
    return ConstrainedBox(
      constraints: const BoxConstraints(minHeight: 52),
      child: OutlinedButton(
        key: Key('qty-preset-${preset.keySuffix}'),
        style: OutlinedButton.styleFrom(
          padding: const EdgeInsets.symmetric(horizontal: 4, vertical: 10),
          backgroundColor: active ? PosColors.primary : PosColors.surface,
          foregroundColor: active ? Colors.white : PosColors.textPrimary,
          side: BorderSide(
            color: active ? PosColors.primary : PosColors.border,
            width: active ? 2 : 1,
          ),
        ),
        onPressed: disabled ? null : () => _selectPreset(preset.qty),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Text(
              '${preset.label} $unit',
              maxLines: 1,
              overflow: TextOverflow.ellipsis,
              style: TextStyle(
                fontWeight: FontWeight.w700,
                fontSize: 13,
                color: active
                    ? Colors.white
                    : (disabled
                        ? PosColors.textSecondary
                        : PosColors.textPrimary),
              ),
            ),
            const SizedBox(height: 2),
            Text(
              formatRupiah((widget.product.sellPrice * preset.qty).round()),
              maxLines: 1,
              overflow: TextOverflow.ellipsis,
              style: PosTheme.tabularAmount.copyWith(
                fontSize: 11,
                fontWeight: FontWeight.w600,
                color: active
                    ? Colors.white.withOpacity(0.92)
                    : PosColors.textSecondary,
              ),
            ),
          ],
        ),
      ),
    );
  }
}
