# Studi Kasus: Manajemen Inventaris Toko

inventaris = [
    {"nama": "cireng", "stok": 20, "harga": 10000},
    {"nama": "cihu", "stok": 10, "harga": 5000},
]

def tampilkan_produk():
    print("=== Daftar Produk ===")
    for produk in inventaris:
        print(f"{produk['nama']} - Stok: {produk['stok']} - Harga: {produk['harga']}")

def tambah_produk(nama, stok, harga):
    inventaris.append({"nama": nama, "stok": stok, "harga": harga})
    print(f"Produk {nama} berhasil ditambahkan!")

tampilkan_produk()
tambah_produk("kentang goreng ",30, 2000)
tampilkan_produk()