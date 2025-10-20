# Daftar jadwal kuliah per hari
jadwal = [
    {"hari": "Senin", "matkul": "Algoritma dan Pemrograman"},
    {"hari": "Selasa", "matkul": "Struktur Data"},
    {"hari": "Rabu", "matkul": "Basis Data"},
    {"hari": "Kamis", "matkul": "Jaringan Komputer"},
    {"hari": "Jumat", "matkul": "Sistem Operasi"}
]

hariInput = input("Masukan hari : ")
# Fungsi untuk menampilkan jadwal berdasarkan hari
def jadwal_hari(hari):
    ditemukan = False
    for data in jadwal:
        if data["hari"].lower() == hari.lower():
            print(f"Jadwal hari {data['hari']}: {data['matkul']}")
            ditemukan = True
            break
    if not ditemukan:
        print("Jadwal untuk hari tersebut tidak ditemukan.")

# Contoh pemanggilan fungsi
jadwal_hari(hariInput)
