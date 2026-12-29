from datetime import datetime

menu = {
    "1": ["Nasi Goreng", 15000],
    "2": ["Mie Ayam", 12000],
    "3": ["Es Teh Manis", 5000],
    "4": ["Kopi Hitam", 7000],
}

keranjang = []

print("=== PROGRAM KASIR WARUNG MAKAN ===")
nama_kasir = input("Masukkan Nama Kasir   : ").strip() or "-"
nama_pembeli = input("Masukkan Nama Pembeli : ").strip() or "Umum"

print("\nDaftar Menu:")
for kode, info in menu.items():
    print(f"{kode}. {info[0]:<15} - Rp {info[1]:,}")


while True:
    pilih = input("\nMasukkan kode menu (atau ketik 'selesai' untuk bayar): ").strip().lower()

    if pilih == "s":
        break

    if pilih in menu:
        try:
            jumlah = int(input(f"Masukkan jumlah {menu[pilih][0]}: "))
            if jumlah <= 0:
                print("Jumlah minimal 1.")
                continue
        except ValueError:
            print("Input jumlah harus berupa angka!")
            continue

        nama_barang = menu[pilih][0]
        harga_satuan = menu[pilih][1]
        subtotal = harga_satuan * jumlah

        keranjang.append({
            "nama": nama_barang,
            "harga": harga_satuan,
            "jumlah": jumlah,
            "subtotal": subtotal
        })
        print(f"-> {jumlah}x {nama_barang} ditambahkan.")
    else:
        print("Kode menu tidak ditemukan, silakan coba lagi.")

if len(keranjang) > 0:
    waktu_transaksi = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    print("\n" + "=" * 42)
    print("              STRUK BELANJA")
    print("=" * 42)
    print(f"Tanggal : {waktu_transaksi}")
    print(f"Kasir   : {nama_kasir}")
    print(f"Pembeli : {nama_pembeli}")
    print("-" * 42)

    total_bayar = 0
    for item in keranjang:
        print(f"{item['nama']} ({item['jumlah']} x Rp {item['harga']:,}) = Rp {item['subtotal']:,}")
        total_bayar += item["subtotal"]

    print("-" * 42)
    print(f"Total Belanja : Rp {total_bayar:,}")

    while True:
        try:
            uang_bayar = int(input("Masukkan uang pembayaran: Rp "))
            if uang_bayar < total_bayar:
                print(f"Uang kurang Rp {total_bayar - uang_bayar:,}. Silakan masukkan lagi.")
            else:
                break
        except ValueError:
            print("Masukkan nominal angka yang valid!")

    kembalian = uang_bayar - total_bayar
    print(f"Uang Bayar    : Rp {uang_bayar:,}")
    print(f"Kembalian     : Rp {kembalian:,}")
    print("=" * 42)
    print("Terima kasih telah berbelanja!")
else:
    print("\nTidak ada transaksi yang dilakukan.")
