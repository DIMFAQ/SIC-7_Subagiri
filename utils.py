# utils.py

def konversi_suhu(nilai, dari, ke):
    """
    Mengonversi suhu antar satuan C/F/K.
    - nilai : angka (int/float)
    - dari  : 'c' | 'f' | 'k' (case-insensitive)
    - ke    : 'c' | 'f' | 'k' (case-insensitive)
    Return: float (hasil konversi)
    Raise: ValueError jika input tidak valid
    """
    if not isinstance(nilai, (int, float)):
        raise ValueError("Nilai suhu harus angka.")

    dari = str(dari).lower().strip()
    ke   = str(ke).lower().strip()

    valid = {"c", "f", "k"}
    if dari not in valid or ke not in valid:
        raise ValueError("Satuan hanya boleh 'C', 'F', atau 'K'.")

    # Kelvin tidak boleh negatif
    if dari == "k" and nilai < 0:
        raise ValueError("Nilai Kelvin tidak boleh negatif.")

    # Jika satuan sama, tidak perlu konversi
    if dari == ke:
        return float(nilai)

    # Konversi ke Celsius sebagai langkah tengah (agar ringkas)
    if dari == "c":
        c = float(nilai)
    elif dari == "f":
        c = (float(nilai) - 32.0) * 5.0/9.0
    else:  # dari == "k"
        c = float(nilai) - 273.15

    # Dari Celsius ke target
    if ke == "c":
        return c
    elif ke == "f":
        return c * 9.0/5.0 + 32.0
    else:  # ke == "k"
        return c + 273.15
