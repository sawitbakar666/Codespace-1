# Program Penghitung Indeks Massa Tubuh (BMI) Sederhana

def hitung_bmi():
    try:
        nama = input("Masukkan nama Anda: ")
        usia = input("Masukkan usia anda: ")
        # Input berat dalam kg
        berat = float(input("Masukkan berat badan Anda (kg): "))

        # Input tinggi dalam cm
        tinggi_cm = float(input("Masukkan tinggi badan Anda (cm): "))

        # Konversi tinggi ke meter
        tinggi_m = tinggi_cm / 100

        # Hitung BMI
        bmi = berat / (tinggi_m ** 2)

        # Tampilkan hasil
        print(f"\nIndeks Massa Tubuh (BMI) Anda: {bmi:.2f}")

        # Kategori BMI
        if bmi < 18.5:
            kategori = "Kurus (Underweight)"
        elif 18.5 <= bmi < 25:
            kategori = "Normal"
        elif 25 <= bmi < 30:
            kategori = "Gemuk (Overweight)"
        else:
            kategori = "Obesitas"

        print(f"Kategori: {kategori}")
        
        return {
            'nama': nama,
            'usia': usia,
            'berat': berat,
            'tinggi': tinggi_cm,
            'bmi': bmi,
            'kategori': kategori
        }

    except ValueError:
        print("Input tidak valid. Harap masukkan angka.")
        return hitung_bmi()


def main():
    daftar_bmi = []
    
    while True:
        data = hitung_bmi()
        daftar_bmi.append(data)
        
        lagi = input("\nTambah data orang lain? (ya/tidak): ").lower()
        if lagi != 'ya':
            break
    
    # Tampilkan rekap data
    print("\n" + "="*60)
    print("REKAP DATA BMI")
    print("="*60)
    for i, data in enumerate(daftar_bmi, 1):
        print(f"\n{i}. Nama: {data['nama']}")
        print(f"   Usia: {data['usia']}")
        print(f"   Berat: {data['berat']} kg")
        print(f"   Tinggi: {data['tinggi']} cm")
        print(f"   BMI: {data['bmi']:.2f}")
        print(f"   Kategori: {data['kategori']}")


# Jalankan program
if __name__ == "__main__":
    main()