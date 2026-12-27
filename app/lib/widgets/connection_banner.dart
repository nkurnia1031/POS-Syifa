import 'package:flutter/material.dart';
import '../state/connection_controller.dart';
import '../theme/pos_theme.dart';

/// Tombol status koneksi di header (dapat di-tap untuk simulasi Online/Offline).
class ConnectionBanner extends StatelessWidget {
  final ConnectionController controller;

  const ConnectionBanner({super.key, required this.controller});

  @override
  Widget build(BuildContext context) {
    return ListenableBuilder(
      listenable: controller,
      builder: (context, _) {
        final online = controller.isOnline;
        final bg = online ? PosColors.primarySoft : PosColors.kasbonSoft;
        final borderColor = online
            ? PosColors.primary.withAlpha(64)
            : PosColors.kasbon.withAlpha(140);
        final fg = online ? PosColors.primary : PosColors.kasbonText;
        final icon =
            online ? Icons.cloud_done_outlined : Icons.cloud_off_outlined;

        return Semantics(
          button: true,
          label: 'Ubah simulasi status koneksi',
          child: InkWell(
            borderRadius: BorderRadius.circular(PosRadii.control),
            onTap: controller.toggleConnection,
            child: ConstrainedBox(
              constraints: const BoxConstraints(minHeight: 48),
              child: Container(
                padding:
                    const EdgeInsets.symmetric(horizontal: 10, vertical: 8),
                decoration: BoxDecoration(
                  color: bg,
                  borderRadius: BorderRadius.circular(PosRadii.control),
                  border: Border.all(color: borderColor),
                ),
                child: Row(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    Icon(icon, size: 17, color: fg),
                    const SizedBox(width: 6),
                    Text(
                      controller.statusLabel,
                      style: TextStyle(
                        color: fg,
                        fontSize: 12,
                        fontWeight: FontWeight.w700,
                      ),
                    ),
                  ],
                ),
              ),
            ),
          ),
        );
      },
    );
  }
}
