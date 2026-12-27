import 'package:flutter/foundation.dart';

/// Mengelola status koneksi (Online / simulasi Offline) pada demo lokal.
class ConnectionController extends ChangeNotifier {
  bool _isOnline;

  ConnectionController({bool initialOnline = true}) : _isOnline = initialOnline;

  bool get isOnline => _isOnline;

  String get statusLabel => _isOnline ? 'Online' : 'Offline - Tersimpan Lokal';

  void toggleConnection() {
    _isOnline = !_isOnline;
    notifyListeners();
  }
}
