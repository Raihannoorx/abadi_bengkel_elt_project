import pandas as pd
from sqlalchemy import create_engine, text

# --- 1. KONFIGURASI KONEKSI ---
# SUMBER (Source) - Port 5433
SRC_URI = 'postgresql://app_user:app_password@localhost:5433/abadi_app'

# TUJUAN (Warehouse) - Port 5434
# Perhatikan user & db name-nya beda!
DST_URI = 'postgresql://data_engineer:data_password@localhost:5434/abadi_dw'

src_engine = create_engine(SRC_URI)
dst_engine = create_engine(DST_URI)

print("🚀 MEMULAI PROSES EL (Extract & Load)...")

def extract_load_table(table_name):
    try:
        # --- EXTRACT ---
        print(f"\n1. [EXTRACT] Menyedot tabel '{table_name}' dari Source...")
        # Baca langsung pakai Pandas
        df = pd.read_sql(f"SELECT * FROM {table_name}", src_engine)
        print(f"   -> Berhasil menyedot {len(df)} baris data.")

        # --- LOAD ---
        print(f"2. [LOAD] Menuangkan ke Warehouse...")
        # Kita masukkan ke schema 'public' di Warehouse
        # if_exists='replace': Biar kalau dijalankan ulang, dia update total
        df.to_sql(table_name, dst_engine, if_exists='replace', index=False)
        print(f"   ✅ Sukses! Tabel '{table_name}' aman di Warehouse.")
        
    except Exception as e:
        print(f"   ❌ Gagal memproses {table_name}: {e}")

# --- EKSEKUSI ---
# Kita pindahkan 3 tabel utama
tables_to_move = ['users', 'products', 'transactions']

for tbl in tables_to_move:
    extract_load_table(tbl)

print("\n🎉 MISI SELESAI! Data Warehouse sudah terisi.")