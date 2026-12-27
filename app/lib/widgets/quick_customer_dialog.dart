import 'package:flutter/material.dart';
import '../data/app_database.dart';
import '../domain/kasbon_service.dart';
import '../theme/pos_theme.dart';

/// Dialog reusable untuk tambah Pelanggan cepat (dipakai Kasir Toko, Jasa Saldo, dan Tab Kasbon).
class QuickCustomerDialog extends StatefulWidget {
  final KasbonService kasbonService;
  final String title;

  const QuickCustomerDialog({
    super.key,
    required this.kasbonService,
    this.title = 'Pelanggan Baru',
  });

  static Future<Customer?> show(
    BuildContext context, {
    required KasbonService kasbonService,
    String title = 'Pelanggan Baru',
  }) {
    return showDialog<Customer>(
      context: context,
      builder: (_) => QuickCustomerDialog(
        kasbonService: kasbonService,
        title: title,
      ),
    );
  }

  @override
  State<QuickCustomerDialog> createState() => _QuickCustomerDialogState();
}

class _QuickCustomerDialogState extends State<QuickCustomerDialog> {
  final _nameCtrl = TextEditingController();
  final _phoneCtrl = TextEditingController();
  bool _saving = false;
  String? _errorText;

  @override
  void dispose() {
    _nameCtrl.dispose();
    _phoneCtrl.dispose();
    super.dispose();
  }

  Future<void> _submit() async {
    setState(() {
      _saving = true;
      _errorText = null;
    });
    try {
      final created = await widget.kasbonService.createQuickCustomer(
        name: _nameCtrl.text,
        phone: _phoneCtrl.text,
      );
      if (!mounted) return;
      Navigator.of(context).pop(created);
    } on ArgumentError catch (e) {
      if (!mounted) return;
      setState(() {
        _errorText = e.message?.toString() ?? 'Nama pelanggan wajib diisi.';
        _saving = false;
      });
    } catch (_) {
      if (!mounted) return;
      setState(() {
        _errorText = 'Gagal menyimpan pelanggan. Silakan coba lagi.';
        _saving = false;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    return AlertDialog(
      title: Text(widget.title),
      content: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          TextField(
            key: const Key('quick-customer-name'),
            controller: _nameCtrl,
            decoration: const InputDecoration(
              labelText: 'Nama Pelanggan',
              border: OutlineInputBorder(),
            ),
            onChanged: (_) {
              if (_errorText != null) setState(() => _errorText = null);
            },
          ),
          const SizedBox(height: 10),
          TextField(
            controller: _phoneCtrl,
            keyboardType: TextInputType.phone,
            decoration: const InputDecoration(
              labelText: 'No. HP (Opsional)',
              border: OutlineInputBorder(),
            ),
          ),
          if (_errorText != null) ...[
            const SizedBox(height: 8),
            Text(
              _errorText!,
              style: const TextStyle(
                color: PosColors.dangerText,
                fontWeight: FontWeight.w600,
              ),
            ),
          ],
        ],
      ),
      actions: [
        TextButton(
          onPressed: _saving ? null : () => Navigator.of(context).pop(),
          child: const Text('Batal'),
        ),
        FilledButton(
          key: const Key('quick-customer-save'),
          onPressed: _saving ? null : _submit,
          child: Text(_saving ? 'Menyimpan...' : 'Simpan'),
        ),
      ],
    );
  }
}
