# Program Penghitung Indeks Massa Tubuh (BMI) Sederhana

def hitung_bmi():
    try:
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

    except ValueError:
        print("Input tidak valid. Harap masukkan angka.")

# Jalankan program
if __name__ == "__main__":
    hitung_bmi()