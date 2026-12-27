import 'package:drift/drift.dart';
import 'package:uuid/uuid.dart';
import '../data/app_database.dart';
import '../theme/pos_theme.dart';

enum BarcodeLookupStatus { matched, notFound, emptyCode }

class BarcodeLookupResult {
  final BarcodeLookupStatus status;
  final String barcode;
  final CatalogProduct? product;

  const BarcodeLookupResult({
    required this.status,
    required this.barcode,
    this.product,
  });
}

/// Seam publik untuk pencarian barcode katalog dan pendaftaran produk cepat.
class BarcodeScanService {
  final AppDatabase _db;
  static const Uuid _uuid = Uuid();

  BarcodeScanService(this._db);

  Future<BarcodeLookupResult> lookupBarcode(String rawCode) async {
    final normalized = rawCode.trim();
    if (normalized.isEmpty) {
      return const BarcodeLookupResult(
        status: BarcodeLookupStatus.emptyCode,
        barcode: '',
      );
    }

    final product = await _db.getProductByBarcode(normalized);
    if (product == null) {
      return BarcodeLookupResult(
        status: BarcodeLookupStatus.notFound,
        barcode: normalized,
      );
    }

    return BarcodeLookupResult(
      status: BarcodeLookupStatus.matched,
      barcode: normalized,
      product: product,
    );
  }

  Future<CatalogProduct> registerQuickProduct({
    required String barcode,
    required String name,
    required String category,
    String unit = PosUnits.pcs,
    required int sellPrice,
    bool trackStock = false,
    double stockQty = 0.0,
    DateTime? initialExpiryDate,
  }) async {
    final cleanBarcode = barcode.trim();
    final cleanName = name.trim();
    if (cleanBarcode.isEmpty) {
      throw ArgumentError('Kode barcode tidak boleh kosong.');
    }
    if (cleanName.isEmpty) {
      throw ArgumentError('Nama produk tidak boleh kosong.');
    }
    if (sellPrice <= 0) {
      throw ArgumentError('Harga jual harus lebih dari Rp0.');
    }
    if (stockQty < 0) {
      throw ArgumentError('Stok awal tidak boleh negatif.');
    }

    return _db.transaction(() async {
      final existing = await _db.getProductByBarcode(cleanBarcode);
      if (existing != null) {
        throw ArgumentError('Barcode sudah terdaftar untuk ${existing.name}.');
      }

      final id = 'prod-${_uuid.v4()}';
      final now = DateTime.now();

      await _db.insertCatalogProduct(
        CatalogProductsCompanion.insert(
          id: id,
          barcode: Value(cleanBarcode),
          name: cleanName,
          category: category,
          unit: Value(unit),
          sellPrice: sellPrice,
          trackStock: Value(trackStock),
          stockQty: Value(trackStock ? stockQty : 0.0),
          updatedAt: now,
        ),
      );

      if (trackStock && stockQty > 0) {
        await _db.insertStockBatch(
          ProductStockBatchesCompanion.insert(
            id: 'batch-${_uuid.v4()}',
            productId: id,
            qtyRemaining: stockQty,
            expiresAt: Value(initialExpiryDate),
            receivedAt: now,
            note: const Value('Stok awal daftar cepat'),
          ),
        );
      }

      final created = await _db.getProductById(id);
      if (created == null) {
        throw StateError('Gagal memuat produk yang baru didaftarkan.');
      }
      return created;
    });
  }
}
