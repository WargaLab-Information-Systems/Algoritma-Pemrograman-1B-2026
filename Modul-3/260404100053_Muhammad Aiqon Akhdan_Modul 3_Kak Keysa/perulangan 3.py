jumlah_A = 0
jumlah_B = 0
jumlah_C = 0
jumlah_D = 0
jumlah_E = 0

total_nilai_akhir = 0
nilai_tertinggi = -1
nilai_terendah = 101

for i in range(1, 11):
    print("Mahasiswa ke-", i)

    nama = input("Nama: ")
    tugas = float(input("Nilai Tugas: "))
    uts = float(input("Nilai UTS: "))
    uas = float(input("Nilai UAS: "))

    nilai_akhir = (tugas * 0.30) + (uts * 0.30) + (uas * 0.40)

    if nilai_akhir >= 85:
        kategori = "A"
        jumlah_A += 1
    elif nilai_akhir >= 75:
        kategori = "B"
        jumlah_B += 1
    elif nilai_akhir >= 65:
        kategori = "C"
        jumlah_C += 1
    elif nilai_akhir >= 50:
        kategori = "D"
        jumlah_D += 1
    else:
        kategori = "E"
        jumlah_E += 1

    total_nilai_akhir += nilai_akhir

    if nilai_akhir > nilai_tertinggi:
        nilai_tertinggi = nilai_akhir
        nama_tertinggi = nama

    if nilai_akhir < nilai_terendah:
        nilai_terendah = nilai_akhir
        nama_terendah = nama

    print("Nilai Akhir:", nilai_akhir)
    print("Kategori:", kategori)

rata_rata = total_nilai_akhir / 10

print("===== HASIL AKHIR =====")
print("Jumlah mahasiswa mendapatkan nilai A:", jumlah_A)
print("Jumlah mahasiswa mendapatkan nilai B:", jumlah_B)
print("Jumlah mahasiswa mendapatkan nilai C:", jumlah_C)
print("Jumlah mahasiswa mendapatkan nilai D:", jumlah_D)
print("Jumlah mahasiswa mendapatkan nilai E:", jumlah_E)

print("Nilai tertinggi:", nilai_tertinggi, "-", nama_tertinggi)
print("Nilai terendah:", nilai_terendah, "-", nama_terendah)
print("Rata-rata nilai akhir:", rata_rata)