def tampilkan_menu():
    print("\n=== SISTEM MANAJEMEN DAFTAR BUKU ===")
    print("1. Tambah Judul Buku")
    print("2. Tampilkan Semua Buku (Terurut A-Z)")
    print("3. Cari Judul Buku")
    print("4. Update Judul Buku")
    print("5. Hapus Judul Buku")
    print("6. Keluar")

def main():
    daftar_buku = []

    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-6): ")

        if pilihan == '1':
            judul = input("Masukkan judul buku baru: ").strip()
            if judul:
                daftar_buku.append(judul)
                print(f"Buku '{judul}' berhasil ditambahkan!")
            else:
                print("Judul buku tidak boleh kosong.")

        elif pilihan == '2':
            print("\n--- DAFTAR BUKU (TERURUT) ---")
            if not daftar_buku:
                print("Daftar buku masih kosong.")
            else:
                # Mengurutkan buku berdasarkan abjad tanpa memedulikan huruf besar/kecil
                buku_terurut = sorted(daftar_buku, key=str.lower)
                for index, buku in enumerate(buku_terurut, start=1):
                    print(f"{index}. {buku}")

        elif pilihan == '3':
            kata_kunci = input("Masukkan kata kunci judul buku yang dicari: ").strip().lower()
            hasil_cari = [buku for buku in daftar_buku if kata_kunci in buku.lower()]
            
            print("\n--- HASIL PENCARIAN ---")
            if hasil_cari:
                for index, buku in enumerate(sorted(hasil_cari, key=str.lower), start=1):
                    print(f"{index}. {buku}")
            else:
                print("Buku tidak ditemukan.")

        elif pilihan == '4':
            if not daftar_buku:
                print("Daftar buku kosong, tidak ada yang bisa diupdate.")
                continue

            # Urutkan daftar asli terlebih dahulu agar nomor index sesuai tampilan
            daftar_buku.sort(key=str.lower)
            print("\n--- PILIH BUKU UNTUK DIUPDATE ---")
            for index, buku in enumerate(daftar_buku, start=1):
                print(f"{index}. {buku}")

            try:
                nomor = int(input("Masukkan nomor buku yang ingin diubah: "))
                if 1 <= nomor <= len(daftar_buku):
                    judul_baru = input("Masukkan judul buku yang baru: ").strip()
                    if judul_baru:
                        judul_lama = daftar_buku[nomor - 1]
                        daftar_buku[nomor - 1] = judul_baru
                        print(f"Berhasil mengubah '{judul_lama}' menjadi '{judul_baru}'.")
                    else:
                        print("Judul baru tidak boleh kosong.")
                else:
                    print("Nomor buku tidak valid.")
            except ValueError:
                print("Harap masukkan angka yang valid.")

        elif pilihan == '5':
            if not daftar_buku:
                print("Daftar buku kosong, tidak ada yang bisa dihapus.")
                continue

            daftar_buku.sort(key=str.lower)
            print("\n--- PILIH BUKU UNTUK DIHAPUS ---")
            for index, buku in enumerate(daftar_buku, start=1):
                print(f"{index}. {buku}")

            try:
                nomor = int(input("Masukkan nomor buku yang ingin dihapus: "))
                if 1 <= nomor <= len(daftar_buku):
                    buku_dihapus = daftar_buku.pop(nomor - 1)
                    print(f"Buku '{buku_dihapus}' berhasil dihapus.")
                else:
                    print("Nomor buku tidak valid.")
            except ValueError:
                print("Harap masukkan angka yang valid.")

        elif pilihan == '6':
            print("Terima kasih! Program selesai.")
            break

        else:
            print("Pilihan tidak valid. Silakan pilih angka 1 sampai 6.")

if __name__ == "__main__":
    main()