import pandas as pd
import random
from faker import Faker
from sqlalchemy import create_engine
import time

# --- KONFIGURASI ---
# Kita konek ke Port 5433 (Source DB yang ada di Docker)
# Format: postgresql://user:password@host:port/database_name
DB_URI = 'postgresql://app_user:app_password@localhost:5433/abadi_app'

# Setup Faker (Bahasa Indonesia)
fake = Faker('id_ID') 
db_engine = create_engine(DB_URI)

print("🚀 MEMULAI MISI: GENERATE DATA PALSU...")

# 1. BIKIN DATA USER (CUSTOMER)
def create_users(n=50):
    print(f"   - Membuat {n} user palsu...")
    users = []
    for _ in range(n):
        users.append({
            'user_id': fake.uuid4(),
            'name': fake.name(),
            'email': fake.email(),
            'city': fake.city(),
            'join_date': fake.date_between(start_date='-1y', end_date='today')
        })
    return pd.DataFrame(users)

# 2. BIKIN DATA PRODUK (SPAREPART)
def create_products():
    print("   - Membuat katalog sparepart...")
    products = [
        {'product_name': 'Tangki Custom Japstyle', 'category': 'Body', 'price': 850000},
        {'product_name': 'Stang Jepit Cafe Racer', 'category': 'Steering', 'price': 150000},
        {'product_name': 'Knalpot Brong Bas', 'category': 'Exhaust', 'price': 450000},
        {'product_name': 'Lampu Depan Daymaker', 'category': 'Lighting', 'price': 350000},
        {'product_name': 'Velg Jari-Jari R17', 'category': 'Wheel', 'price': 600000},
        {'product_name': 'Spion Jalu', 'category': 'Accessory', 'price': 75000},
        {'product_name': 'Oli Samping Wangi', 'category': 'Oil', 'price': 45000},
        {'product_name': 'Shockbreaker Tabung', 'category': 'Suspension', 'price': 320000}
    ]
    return pd.DataFrame(products)

# 3. BIKIN DATA TRANSAKSI
def create_transactions(users_df, products_df, n=500):
    print(f"   - Mensimulasikan {n} transaksi toko...")
    transactions = []
    for _ in range(n):
        # Ambil user acak dan produk acak
        user = users_df.sample(1).iloc[0]
        product = products_df.sample(1).iloc[0]
        
        qty = random.randint(1, 4)
        
        transactions.append({
            'transaction_id': fake.uuid4(),
            'user_id': user['user_id'],
            'product_name': product['product_name'],
            'quantity': qty,
            'total_price': product['price'] * qty,
            'transaction_date': fake.date_time_between(start_date='-30d', end_date='now')
        })
    return pd.DataFrame(transactions)

# --- EKSEKUSI ---
try:
    # A. Generate Data di Memory
    df_users = create_users(100)
    df_products = create_products()
    df_transactions = create_transactions(df_users, df_products, 500)

    # B. Masukkan ke Database (Load)
    print("\n🚚 MENGIRIM DATA KE DATABASE (Docker)...")
    
    # if_exists='replace': Hapus tabel lama, ganti baru (cocok buat latihan)
    df_users.to_sql('users', db_engine, if_exists='replace', index=False)
    print("   ✅ Tabel 'users' terisi.")
    
    df_products.to_sql('products', db_engine, if_exists='replace', index=False)
    print("   ✅ Tabel 'products' terisi.")
    
    df_transactions.to_sql('transactions', db_engine, if_exists='replace', index=False)
    print("   ✅ Tabel 'transactions' terisi.")

    print("\n🎉 MISI SUKSES! Data sudah masuk ke 'Iron Source DB'.")

except Exception as e:
    print(f"\n❌ ERROR: {e}")
    print("Tips: Pastikan Docker nyala dan port 5433 bisa diakses.")