# tugas_form.py

# Input dari user
nama = input("Masukkan Nama: ")
email = input("Masukkan Email: ")

# Validasi input nilai
while True:
    try:
        nilai = float(input("Masukkan Nilai Ujian: "))
        break
    except ValueError:
        print("Nilai harus berupa angka. Silakan coba lagi.")

# Struktur kendali untuk menentukan Lulus atau Remedial
if nilai > 70:
    status = "Lulus"
else:
    status = "Remedial"

# Tampilkan hasil
print("\n=== Hasil Ujian ===")
print(f"Nama       : {nama}")
print(f"Email      : {email}")
print(f"Nilai      : {nilai}")
print(f"Status     : {status}")

