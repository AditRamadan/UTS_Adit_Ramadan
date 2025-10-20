def hitung_ongkir(berat_kg, kota, asuransi=False):
    """Menghitung ongkos kirim berdasarkan kota, berat, dan opsi asuransi."""
    tarif_dasar = {
        "Jakarta": 10000,
        "Bandung": 12000,
        "Surabaya": 15000,
        "Yogyakarta": 13000
    }

    if kota not in tarif_dasar:
        return "Kota tidak tersedia dalam daftar tarif."

    ongkir = tarif_dasar[kota] + (2000 * berat_kg)

    if asuransi:
        ongkir += 3000

    return ongkir


print(hitung_ongkir.__doc__) # Untuk memamngil docstringnya
print(hitung_ongkir(2, "Solo"))            # contoh pemanggilan kota yang tidak terdaftar
print(hitung_ongkir(2, "Yogyakarta"))            # contoh pemanggilan Tanpa asuransi
print(hitung_ongkir(3, "Surabaya", True))     # yang ini Dengan asuransi

