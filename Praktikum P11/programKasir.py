MENU = {
    "1": ("Nasi Goreng", 15000),
    "2": ("Mie Ayam", 13000),
    "3": ("Soto Ayam", 14000),
    "4": ("Es Teh", 4000),
    "5": ("Es Jeruk", 6000),
}


def tampilkan_menu():
    print("\n=== DAFTAR MENU ===")
    for kode, (nama, harga) in MENU.items():
        print(f"{kode}. {nama:<15} Rp {harga:,}")
    print("===================")


def hitung_diskon(subtotal):
    if subtotal >= 500_000:
        return 0.10
    if subtotal >= 200_000:
        return 0.05
    return 0.0


def jalankan_kasir():
    keranjang = []  # (nama, harga, jumlah, subtotal_item)

    while True:
        tampilkan_menu()
        kode = input("Pilih kode barang (atau 's' untuk selesai): ").strip().lower()
        if kode == "s":
            break
        if kode not in MENU:
            print("Kode tidak valid, coba lagi.")
            continue

        try:
            jumlah = int(input("Jumlah beli: "))
            if jumlah <= 0:
                print("Jumlah harus lebih dari 0.")
                continue
        except ValueError:
            print("Masukkan angka yang valid.")
            continue

        nama, harga = MENU[kode]
        subtotal_item = harga * jumlah
        keranjang.append((nama, harga, jumlah, subtotal_item))
        print(f"Ditambahkan: {nama} x{jumlah} = Rp {subtotal_item:,}")

    if not keranjang:
        print("Tidak ada transaksi.")
        return

    subtotal = sum(item[3] for item in keranjang)
    persen_diskon = hitung_diskon(subtotal)
    potongan = int(subtotal * persen_diskon)
    total_akhir = subtotal - potongan

    print("\n========== STRUK PEMBELIAN ==========")
    for nama, harga, jumlah, subtotal_item in keranjang:
        print(f"{nama:<14} {jumlah} x {harga:>6,} = Rp {subtotal_item:>8,}")
    print("-------------------------------------")
    print(f"Subtotal       : Rp {subtotal:>10,}")
    print(f"Diskon ({int(persen_diskon * 100)}%)   : Rp {potongan:>10,}")
    print(f"Total Bayar    : Rp {total_akhir:>10,}")

    while True:
        try:
            bayar = int(input("Uang bayar (Rp): "))
            if bayar < total_akhir:
                print(f"Uang kurang Rp {total_akhir - bayar:,}.")
                continue
            break
        except ValueError:
            print("Masukkan nominal angka yang valid.")

    kembalian = bayar - total_akhir
    print(f"Kembalian      : Rp {kembalian:>10,}")
    print("Terima kasih sudah berbelanja!")
    print("=====================================")


if __name__ == "__main__":
    jalankan_kasir()
