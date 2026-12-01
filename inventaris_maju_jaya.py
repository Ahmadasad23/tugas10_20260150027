KATEGORI_BARANG = ("Laptop", "Smartphone", "Aksesoris", "Komponen")

database_barang = [
    {
        "id_barang": "ELK-01",
        "nama": "Asus ROG",
        "harga": 15000000,
        "stok": 5,
        "kategori": "Laptop",
    }
]

set_id_terdaftar = {"ELK-01"}


def input_angka_positif(prompt):
    """Meminta input bilangan bulat >= 0 dengan validasi try-except ValueError."""
    while True:
        try:
            nilai = int(input(prompt).strip())
            if nilai < 0:
                print("Error: Nilai tidak boleh negatif. Silakan masukkan ulang.")
                continue
            return nilai
        except ValueError:
            print("Error: Input harus berupa angka bulat. Silakan masukkan ulang.")


def pilih_kategori():
    """Menampilkan pilihan kategori dari Tuple dan mengembalikan kategori terpilih."""
    print("\nPilih Kategori Barang:")
    for idx, kategori in enumerate(KATEGORI_BARANG, start=1):
        print(f"  {idx}. {kategori}")

    while True:
        try:
            pilihan = int(input(f"Masukkan nomor kategori (1-{len(KATEGORI_BARANG)}): ").strip())
            if 1 <= pilihan <= len(KATEGORI_BARANG):
                return KATEGORI_BARANG[pilihan - 1]
            print(f"Error: Pilih angka antara 1 sampai {len(KATEGORI_BARANG)}.")
        except ValueError:
            print("Error: Masukkan nomor kategori yang valid (angka).")


def tambah_barang():
    """Fitur 1: Menambah barang baru dengan validasi Set dan Error Handling."""
    print("\n--- TAMBAH BARANG BARU ---")
    id_barang = input("Masukkan ID Barang (contoh: ELK-02): ").strip().upper()

    if not id_barang:
        print("Error: ID Barang tidak boleh kosong.")
        return

    if id_barang in set_id_terdaftar:
        print(f"Error: ID Barang '{id_barang}' sudah terdaftar! Gunakan ID lain.")
        return

    nama = input("Masukkan Nama Barang: ").strip()
    while not nama:
        print("Error: Nama Barang tidak boleh kosong.")
        nama = input("Masukkan Nama Barang: ").strip()

    kategori = pilih_kategori()
    harga = input_angka_positif("Masukkan Harga Barang (Rp): ")
    stok = input_angka_positif("Masukkan Stok Barang: ")

    barang_baru = {
        "id_barang": id_barang,
        "nama": nama,
        "harga": harga,
        "stok": stok,
        "kategori": kategori,
    }

    database_barang.append(barang_baru)
    set_id_terdaftar.add(id_barang)
    print(f"Sukses: Barang '{nama}' ({id_barang}) berhasil ditambahkan.")


def format_rupiah(nominal):
    """Mengubah angka menjadi format rupiah sederhana (contoh: Rp15.000.000)."""
    return "Rp" + f"{nominal:,}".replace(",", ".")


def lihat_semua_barang():
    """Fitur 2: Menampilkan seluruh barang dalam tabel rapi + status stok."""
    print("\n--- DAFTAR INVENTARIS TOKO MAJU JAYA ---")
    if not database_barang:
        print("Belum ada data barang di dalam inventaris.")
        return

    header = f"{'ID':<10} | {'Nama Barang':<22} | {'Kategori':<12} | {'Harga':<16} | {'Stok':<5} | {'Status Stok'}"
    garis = "-" * len(header)
    print(garis)
    print(header)
    print(garis)

    for barang in database_barang:
        status_stok = "Stok Menipis" if barang["stok"] < 3 else "Aman"
        print(
            f"{barang['id_barang']:<10} | "
            f"{barang['nama']:<22} | "
            f"{barang['kategori']:<12} | "
            f"{format_rupiah(barang['harga']):<16} | "
            f"{barang['stok']:<5} | "
            f"{status_stok}"
        )

    print(garis)


def hapus_barang():
    """Fitur 3: Menghapus barang berdasarkan ID dari List dan Set."""
    print("\n--- HAPUS BARANG ---")
    id_target = input("Masukkan ID Barang yang ingin dihapus: ").strip().upper()

    barang_ditemukan = None
    for barang in database_barang:
        if barang["id_barang"] == id_target:
            barang_ditemukan = barang
            break

    try:
        if barang_ditemukan is None:
            raise KeyError(id_target)

        database_barang.remove(barang_ditemukan)
        set_id_terdaftar.discard(id_target)
        print(f"Sukses: Barang dengan ID '{id_target}' berhasil dihapus.")
    except KeyError:
        print("Barang tidak ditemukan")


def tampilkan_menu():
    """Menampilkan menu utama aplikasi CLI."""
    print("\n==========================================")
    print("   SISTEM INVENTARIS TOKO 'MAJU JAYA'")
    print("==========================================")
    print("1. Tambah Barang")
    print("2. Lihat Semua Barang")
    print("3. Hapus Barang")
    print("4. Keluar")
    print("==========================================")


def main():
    """Menjalankan loop utama program CLI."""
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-4): ").strip()

        if pilihan == "1":
            tambah_barang()
        elif pilihan == "2":
            lihat_semua_barang()
        elif pilihan == "3":
            hapus_barang()
        elif pilihan == "4":
            print("\nTerima kasih telah menggunakan Sistem Inventaris Toko Maju Jaya. Sampai jumpa!")
            break
        else:
            print("Error: Pilihan menu tidak valid. Silakan pilih angka 1 sampai 4.")


if __name__ == "__main__":
    main() 