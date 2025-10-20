# Soal 1 B

# Input tiga harga
harga1 = int(input("Masukkan harga barang 1: "))
harga2 = int(input("Masukkan harga barang 2: "))
harga3 = int(input("Masukkan harga barang 3: "))

# Hitung total
total = harga1 + harga2 + harga3

# Cek diskon
if total >= 100_000:
    diskon = 0.05 * total
    total_akhir = total - diskon
    print(f"\nTotal: Rp{total:.2f}")
    print(f"Diskon 5%: Rp{diskon:.2f}")
    print(f"Total Akhir: Rp{total_akhir:.2f}")
else:
    print(f"\nTotal: Rp{total:.2f}")