
menu = [
    ["Nasi Goreng", 15000],
    ["Mie Ayam", 12000],
    ["Es Teh", 5000],
    ["Es Jeruk", 7000]
]

daftar_pesanan = []

def tampilkan_menu():
    print("=========================")
    print("       DAFTAR MENU       ")
    print("=========================")
    for nomor, item in enumerate(menu, start=1):
        print(nomor, ".", item[0], "- Rp", item[1])

def admin():
    while True:
        print("================================")
        print("===== SELAMAT DATANG ADMIN =====")
        print("================================")
        print("1. Lihat Menu")
        print("2. Menambah Menu")
        print("3. Ubah Menu")
        print("4. Hapus Menu")
        print("5. lihat pesanan customer")
        print("6. Logout")


        try:
            pilih = int(input("Pilih menu: "))

            if pilih == 1:
                tampilkan_menu()


            elif pilih == 2:
                nama = input("Nama makanan/minuman: ")
                harga = int(input("Harga: "))

                if harga > 0:
                    menu.append([nama, harga])
                    print("Menu berhasil ditambahkan!")
                else:
                    print("Harga harus lebih dari 0!")


            elif pilih == 3:
                tampilkan_menu()
                nomor = int(input("Nomor menu yang diubah: "))

                if nomor >= 1 and nomor <= len(menu):
                    nama = input("Nama baru: ")
                    harga = int(input("Harga baru: "))

                    if harga > 0:
                        menu[nomor - 1] = [nama, harga]
                        print("Menu berhasil diubah!")
                    else:
                        print("Harga tidak valid!")
                else:
                    print("Nomor menu tidak ditemukan!")


            elif pilih == 4:
                tampilkan_menu()
                nomor = int(input("Nomor menu yang dihapus: "))

                if nomor >= 1 and nomor <= len(menu):
                    del menu[nomor - 1]
                    print("Menu berhasil dihapus!")
                else:
                    print("Nomor menu tidak ditemukan!")


            elif pilih == 5:
                print("=== PESANAN CUSTOMER ===")

                if daftar_pesanan == []:
                    print("Belum ada pesanan!")
                else:
                    for pesanan in daftar_pesanan:
                        print("Nama:", pesanan["nama"])
                        print("Pesanan:", pesanan["detail"])
                        print("Total: Rp", pesanan["total"])



            elif pilih == 6:
                print("Admin logout.")
                return


            else:
                print("Pilihan tidak tersedia coba dipilih kembali..!")


        except ValueError:
            print("Masukkan angka yang benar!")


def customer(nama):
    pesanan = {}


    while True:
        print("===============================")
        print("   SELAMAT DATANG DI TOKO KAMI ")
        print("===== DISILAHKAN DIPILIH  =====")
        print("===============================")
        print("1. Lihat Menu")
        print("2. Membeli")
        print("3. Tambah Pesanan")
        print("4. Batalkan Pesanan")
        print("5. Lihat Pesanan")
        print("6. Bayar Pesanan")
        print("7. keluar")

        try:
            pilih = int(input("Pilih menu: "))

            if pilih == 1:
                tampilkan_menu()


            elif pilih == 2:
                tampilkan_menu()
                nomor = int(input("Pilih nomor menu: "))
                jumlah = int(input("Jumlah: "))

                if nomor >= 1 and nomor <= len(menu) and jumlah > 0:
                    if nomor in pesanan:
                        pesanan[nomor] += jumlah
                    else:
                        pesanan[nomor] = jumlah

                    print("Pesanan berhasil ditambahkan!")
                else:
                    print("Nomor atau jumlah tidak valid!")

            elif pilih == 3:
                            tampilkan_menu()
                            nomor = int(input("Pilih nomor menu: "))
                            jumlah = int(input("Jumlah: "))
            
                            if nomor >= 1 and nomor <= len(menu) and jumlah > 0:
                                if nomor in pesanan:
                                    pesanan[nomor] += jumlah
                                else:
                                    pesanan[nomor] = jumlah
            
                                print("Pesanan berhasil ditambahkan!")
                            else:
                                print("Nomor atau jumlah tidak valid!")

            elif pilih == 4:
                if pesanan == {}:
                    print("Belum ada pesanan!")
                else:
                    print("Pesanan saat ini:")
                    for nomor in pesanan:
                        print(nomor, menu[nomor - 1][0],
                              "Jumlah:", pesanan[nomor])

                    nomor = int(input("Nomor menu yang dibatalkan: "))

                    if nomor in pesanan:
                        del pesanan[nomor]
                        print("Pesanan berhasil dibatalkan!")
                    else:
                        print("Pesanan tidak ditemukan!")


            elif pilih == 5:
                total = 0
                print("=== PESANAN ANDA ===")

                for nomor in pesanan:
                    nama_menu = menu[nomor - 1][0]
                    harga = menu[nomor - 1][1]
                    jumlah = pesanan[nomor]
                    subtotal = harga * jumlah

                    print(nama_menu, "x", jumlah,
                          "= Rp", subtotal)
                    total += subtotal

                print("Total: Rp", total)

                if pesanan == {}:
                    print("Pesanan masih kosong!")



            elif pilih == 6:
                if pesanan == {}:
                    print("Pesanan masih kosong!")
                    continue

                total = 0

                for nomor in pesanan:
                    harga = menu[nomor - 1][1]
                    jumlah = pesanan[nomor]
                    total += harga * jumlah

                print("Total pembayaran: Rp", total)

                while True:
                    try:
                        bayar = int(input("Masukkan uang pembayaran: Rp "))

                        if bayar < total:
                            print("Uang kurang! Silakan masukkan kembali.")
                        else:
                            kembalian = bayar - total
                            print("==============================")
                            print("       STRUK PEMBAYARAN       ")
                            print("==============================")
                            print("Nama Customer:", nama)
                            print("------------------------------")

                            for nomor in pesanan:
                                nama_menu = menu[nomor - 1][0]
                                harga = menu[nomor - 1][1]
                                jumlah = pesanan[nomor]
                                subtotal = harga * jumlah

                                print(nama_menu)
                                print("Jumlah:", jumlah)
                                print("Harga: Rp", harga)
                                print("Subtotal: Rp", subtotal)

                            print("------------------------------")
                            print("Total: Rp", total)
                            print("Bayar: Rp", bayar)

                            if kembalian == 0:
                                print("Pembayaran pas!")
                            else:
                                print("Kembalian: Rp", kembalian)

                            print("Pembayaran berhasil!")
                            print("Terima kasih sudah berbelanja!")
                            print("==============================")
                            exit()

                    except ValueError:
                        print("Masukkan angka yang benar!")

            elif pilih == 7:
                print("Anda logout.")
                return

            else:
                print("Pilihan anda tidak tersedia cobak di pilih kembali....")

        except ValueError:
            print("Masukkan angka yang benar!")


while True:
    print("=== SISTEM PEMESANAN ===")
    print("Hai, ini dengan siapa?")
    print("1. Admin")
    print("2. Customer")
    print("3. keluar")

    try:
        pilihan = int(input("Pilih login: "))

        if pilihan == 1:

            while True:
                nama = input("Username : ")
                password = input("Password : ")
                if password == "admin" and nama == "ansori":
                    print("Login anda berhasil!")
                    admin()
                    break
                else:
                    print("password yang anda masukkan salah coba diulang kembali..!")
                    continue

        elif pilihan == 2:

            while True:
                nama = input("Username : ")
                password = input("Password : ")
                if password == "bismillah" and nama == "ahmad" :
                    print("Login anda berhasil!")
                    customer(nama)
                    break
                else:
                    print("password yang anda masukkan salah coba diulang kembali..!")
                    continue

        elif pilihan == 3:
            keluar = input("Anda bener bener ingin keluar ? (y/n) :").lower()

            if keluar == "y":
                exit()
            elif keluar == "n":
                print("bisa di pilih kembali")
                break
                

        else:
            print("pilihan anda tidak tersedia coba diulang kembali..!")

    except ValueError:
        print("Masukkan angka yang benar!")