/*
    MODEL: laporan_omzet
    Tugas: Menggabungkan transaksi dengan produk untuk hitung total cuan.
*/

WITH transaksi_mentah AS (
    -- Ambil data dari tabel mentah di Warehouse
    SELECT * FROM public.transactions
),

produk AS (
    -- Ambil data master produk
    SELECT * FROM public.products
)

SELECT
    t.product_name,
    p.category,
    COUNT(t.transaction_id) as jumlah_transaksi,
    SUM(t.quantity) as total_barang_terjual,
    SUM(t.total_price) as total_omzet
FROM transaksi_mentah t
LEFT JOIN produk p ON t.product_name = p.product_name
GROUP BY 1, 2
ORDER BY total_omzet DESC