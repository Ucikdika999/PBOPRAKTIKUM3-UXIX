class Karyawan:
    def __init__(self, nik, nama, jabatan):
        self.nik = nik
        self.nama = nama
        self.jabatan = jabatan


class SistemKaryawan:
    def __init__(self):
        self.database = []

    def tampilkan_menu(self):
        print("\n==============================")
        print("        MENU PROGRAM")
        print("==============================")
        print("1. Tambah Karyawan")
        print("2. Cari Karyawan (NIK)")
        print("3. Lihat Semua")
        print("4. Keluar")
        print("==============================")

    def tambah_karyawan(self):
        print("\n--- Tambah Karyawan ---")
        nik = input("Masukkan NIK   : ")
        nama = input("Masukkan Nama  : ")
        jabatan = input("Masukkan Jabatan: ")

        # cek duplikat
        for k in self.database:
            if k.nik == nik:
                print("❌ NIK sudah ada!")
                return

        self.database.append(Karyawan(nik, nama, jabatan))

        print("✅ Karyawan berhasil ditambahkan!")

    def cari_karyawan(self):
        print("\n--- Cari Karyawan ---")
        nik = input("Masukkan NIK: ")

        for k in self.database:
            if k.nik == nik:
                print("\n=== HASIL ===")
                print(f"NIK     : {k.nik}")
                print(f"Nama    : {k.nama}")
                print(f"Jabatan : {k.jabatan}")
                return

        print("❌ Data tidak ditemukan!")

    def tampilkan_semua(self):
        print("\n=== DATA KARYAWAN ===")
        if not self.database:
            print("Data kosong!")
            return

        for k in self.database:
            print(f"{k.nik} | {k.nama} | {k.jabatan}")


# ========================
# PROGRAM UTAMA
# ========================

sistem = SistemKaryawan()

while True:
    sistem.tampilkan_menu()
    pilihan = input("Pilihan: ")

    if pilihan == "1":
        sistem.tambah_karyawan()
    elif pilihan == "2":
        sistem.cari_karyawan()
    elif pilihan == "3":
        sistem.tampilkan_semua()
    elif pilihan == "4":
        print("Program selesai.")
        break
    else:
        print("Pilihan tidak valid!")