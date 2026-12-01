jumlah_beasiswa_penuh = 0

for i in range(1, 11):
    print("\nMahasiswa ke-", i)

    nama = input("Nama: ")
    ipk = float(input("IPK: "))
    penghasilan = float(input("Penghasilan orang tua: "))

    if ipk < 3.00:
        print("Tidak memenuhi syarat karena IPK kurang dari 3,00")
        continue

    if penghasilan <= 3000000:
        if jumlah_beasiswa_penuh >= 3:
            print("Kuota beasiswa penuh sudah habis.")
            continue

        status = "Beasiswa Penuh"
        jumlah_beasiswa_penuh += 1

    elif penghasilan <= 5000000:
        status = "Beasiswa Sebagian"

    else:
        status = "Tidak Mendapatkan Beasiswa"

    print("Nama:", nama)
    print("IPK:", ipk)
    print("Penghasilan: Rp", int(penghasilan))
    print("Hasil:", status)

    if jumlah_beasiswa_penuh == 3:
        print("Kuota 3 mahasiswa beasiswa penuh telah terpenuhi.")
        break