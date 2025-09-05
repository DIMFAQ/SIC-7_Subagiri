# main.py
from utils import konversi_suhu

SIMBOL = {"c": "°C", "f": "°F", "k": "K"}

def baca_suhu(prompt):
    teks = input(prompt).strip()
    try:
        return float(teks)
    except ValueError:
        raise ValueError("Nilai suhu harus berupa angka (contoh: 36.6).")

def baca_satuan(prompt):
    s = input(prompt).strip().lower()
    if s not in {"c", "f", "k"}:
        raise ValueError("Satuan hanya C/F/K.")
    return s

def main():
    print("=== KONVERSI SUHU ===")
    try:
        nilai = baca_suhu("Masukkan nilai suhu: ")
        dari  = baca_satuan("Dari satuan (C/F/K): ")
        ke    = baca_satuan("Ke satuan (C/F/K): ")

        hasil = konversi_suhu(nilai, dari, ke)
        # tampilkan 1 angka di belakang koma untuk F & C, dan 2 untuk K (opsional)
        print(f"Hasil: {nilai}{SIMBOL[dari]} = {hasil:.1f}{SIMBOL[ke]}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
