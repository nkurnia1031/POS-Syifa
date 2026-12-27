import 'package:flutter/material.dart';
import 'data/app_database.dart';
import 'screens/pos_shell_screen.dart';
import 'state/connection_controller.dart';
import 'theme/pos_theme.dart';

void main() {
  WidgetsFlutterBinding.ensureInitialized();
  final database = AppDatabase();
  final connectionController = ConnectionController();
  runApp(
    PosSyifaApp(
      database: database,
      connectionController: connectionController,
    ),
  );
}

class PosSyifaApp extends StatelessWidget {
  final AppDatabase database;
  final ConnectionController connectionController;

  const PosSyifaApp({
    super.key,
    required this.database,
    required this.connectionController,
  });

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'POS-Syifa',
      debugShowCheckedModeBanner: false,
      theme: PosTheme.light(),
      home: PosShellScreen(
        database: database,
        connectionController: connectionController,
      ),
    );
  }
}
