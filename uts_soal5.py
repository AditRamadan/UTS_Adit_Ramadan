import os
import csv
import json
import logging

# --- Konfigurasi Logging ---
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

def main():
    logging.info("Program mulai dijalankan...")

    # 1) Membuat folder data
    folder_path = "data"
    os.makedirs(folder_path, exist_ok=True)

    # 2) Menulis CSV data/presensi.csv
    csv_file = os.path.join(folder_path, "presensi.csv")
    data_presensi = [
        ["nim", "nama", "hadir_uts"],
        ["101", "Budi", 1],
        ["102", "Siti", 0],
        ["103", "Andi", 1]
    ]

    try:
        with open(csv_file, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerows(data_presensi)
        logging.info("File CSV berhasil dibuat.")
    except Exception as e:
        logging.error(f"Gagal menulis CSV: {e}")
        return

    # 3) Membaca kembali CSV dan menghitung total/persentase
    try:
        with open(csv_file, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            data = list(reader)

        total = len(data)
        hadir = sum(int(row["hadir_uts"]) for row in data)
        persentase = (hadir / total) * 100 if total > 0 else 0

        ringkasan = {
            "total_mahasiswa": total,
            "hadir": hadir,
            "tidak_hadir": total - hadir,
            "persentase_hadir": f"{persentase:.2f}%"
        }

        # Simpan ke JSON
        json_file = os.path.join(folder_path, "ringkasan.json")
        with open(json_file, mode="w", encoding="utf-8") as file:
            json.dump(ringkasan, file, indent=4)
        logging.info("File JSON ringkasan berhasil dibuat.")

    except Exception as e:
        logging.error(f"Gagal membaca atau menulis data: {e}")
        return

    logging.info("Program selesai dengan sukses!")

# Jalankan program
if __name__ == "__main__":
    main()
