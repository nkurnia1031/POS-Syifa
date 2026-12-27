import 'package:flutter/material.dart';
import '../domain/store_checkout_service.dart';
import '../theme/pos_theme.dart';

/// Bottom sheet Produk Nominal Bebas dengan keypad angka besar (minimal 48px).
class OpenPriceSheet extends StatefulWidget {
  const OpenPriceSheet({super.key});

  @override
  State<OpenPriceSheet> createState() => _OpenPriceSheetState();
}

class _OpenPriceSheetState extends State<OpenPriceSheet> {
  String _selectedCategory = PosCategories.sayuranIkan;
  String _rawDigits = '';

  int get _parsedAmount => int.tryParse(_rawDigits) ?? 0;

  void _append(String digits) {
    final isZeroInput = digits == '0' || digits == '000';
    if (_parsedAmount == 0 && isZeroInput) return;

    final next = _parsedAmount == 0 ? digits : '$_rawDigits$digits';
    if (next.length > 9) return;
    setState(() => _rawDigits = next);
  }

  void _backspace() {
    if (_rawDigits.isEmpty) return;
    setState(() {
      _rawDigits = _rawDigits.substring(0, _rawDigits.length - 1);
    });
  }

  void _clear() => setState(() => _rawDigits = '');

  void _submit() {
    if (_parsedAmount <= 0) return;
    final item = CartItem(
      key: 'nominal-${DateTime.now().microsecondsSinceEpoch}',
      type: CartItemType.nominalBebas,
      label: _selectedCategory,
      category: _selectedCategory,
      unitPrice: _parsedAmount,
      qty: 1,
    );
    Navigator.of(context).pop(item);
  }

  @override
  Widget build(BuildContext context) {
    return SafeArea(
      child: Padding(
        padding: const EdgeInsets.fromLTRB(16, 16, 16, 20),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                Text(
                  'Tambah Nominal Bebas',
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
            Wrap(
              spacing: 8,
              runSpacing: 8,
              children: PosCategories.nominalBebas.map((cat) {
                final active = cat == _selectedCategory;
                return ConstrainedBox(
                  constraints: const BoxConstraints(minHeight: 48),
                  child: ChoiceChip(
                    label: Text(cat),
                    selected: active,
                    selectedColor: PosColors.primary,
                    labelStyle: TextStyle(
                      color: active ? Colors.white : PosColors.textPrimary,
                      fontWeight: FontWeight.w600,
                    ),
                    onSelected: (_) => setState(() => _selectedCategory = cat),
                  ),
                );
              }).toList(),
            ),
            const SizedBox(height: 12),
            Container(
              padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 14),
              decoration: BoxDecoration(
                color: PosColors.canvas,
                borderRadius: BorderRadius.circular(12),
                border: Border.all(color: PosColors.border),
              ),
              child: Text(
                formatRupiah(_parsedAmount),
                textAlign: TextAlign.right,
                style: PosTheme.totalAmount.copyWith(fontSize: 28),
              ),
            ),
            const SizedBox(height: 12),
            _buildKeypadRow(['1', '2', '3']),
            const SizedBox(height: 8),
            _buildKeypadRow(['4', '5', '6']),
            const SizedBox(height: 8),
            _buildKeypadRow(['7', '8', '9']),
            const SizedBox(height: 8),
            Row(
              children: [
                Expanded(child: _keyButton('000', () => _append('000'))),
                const SizedBox(width: 8),
                Expanded(child: _keyButton('0', () => _append('0'))),
                const SizedBox(width: 8),
                Expanded(
                  child: OutlinedButton(
                    onPressed: _backspace,
                    onLongPress: _clear,
                    child: const Icon(Icons.backspace_outlined, size: 20),
                  ),
                ),
              ],
            ),
            const SizedBox(height: 14),
            FilledButton(
              key: const Key('open-price-submit'),
              onPressed: _parsedAmount > 0 ? _submit : null,
              child: const Text('Tambah ke Keranjang'),
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildKeypadRow(List<String> keys) {
    return Row(
      children: [
        for (var i = 0; i < keys.length; i++) ...[
          if (i > 0) const SizedBox(width: 8),
          Expanded(child: _keyButton(keys[i], () => _append(keys[i]))),
        ],
      ],
    );
  }

  Widget _keyButton(String label, VoidCallback onTap) {
    return OutlinedButton(
      onPressed: onTap,
      child: Text(
        label,
        style: PosTheme.tabularAmount.copyWith(fontSize: 18),
      ),
    );
  }
}
