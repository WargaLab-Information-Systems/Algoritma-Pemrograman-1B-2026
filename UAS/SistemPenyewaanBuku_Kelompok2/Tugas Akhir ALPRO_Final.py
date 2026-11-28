buku = {
    "B001": {"judul": "Python Pemula", "penulis": "Didin", "kategori": "Pemrograman", "stok": 5},
    "B002": {"judul": "Dasar Sistem Operasi", "penulis": "Putra","kategori": "Teknologi","stok": 3},
    "B003": {"judul": "Jaringan Komputer", "penulis": "Putri", "kategori": "Jaringan", "stok": 4},
    "B004": {"judul": "Python Untuk PAUD", "penulis": "Afay", "kategori": "Pemrograman", "stok": 8},
}

akun_admin = {
    "username": "ADMIN",
    "password": "admin123"
}

anggota = {}

peminjaman = []

kategori_buku = set()

for data_buku in buku.values():
    kategori_buku.add(data_buku["kategori"])

def menu_awal():
    while True:
        print("\n=====================================")
        print(" SISTEM PEMINJAMAN BUKU PERPUSTAKAAN")
        print("=====================================")
        print("1. Login")
        print("2. Daftar Akun")
        print("3. Keluar")

        pilihan_menu_awal = ("1", "2", "3")

        pilihan = input_pilihan("Pilih menu: ", pilihan_menu_awal)
        
        if pilihan == "1":
            login()
        elif pilihan == "2":
            daftar_akun()
        elif pilihan == "3":
            print("Terima kasih telah menggunakan sistem perpustakaan.")
            break

def login():
    print("\n========== LOGIN ==========")

    username = input_teks("Username: ").upper()
    password = input_teks("Password: ")

    if username == akun_admin["username"] and password == akun_admin["password"]:
        print("--------------------------------------")
        print("Login berhasil. Selamat datang, Admin!")
        menu_admin()
        return

    if username in anggota and anggota[username]["password"] == password:
        print(f"\nLogin berhasil. Selamat datang, {anggota[username]['nama']}!")
        menu_anggota(username)
        return

    print("\nLogin gagal.")
    print("Pastikan akun terdaftar dan masukkan data login dengan benar.")

def daftar_akun():
    print("\n========== DAFTAR AKUN ==========")

    username = input_teks("username: ").upper()

    if username == akun_admin["username"] or username in anggota:
        print("\nUsername sudah digunakan.")
        return

    password = input_teks("password: ")
    while True:
        nama = input_teks("Nama Lengkap: ")

        if nama.replace(" ", "").isalpha():
            break

        print("Nama hanya boleh berisi huruf dan spasi.")
    while True:
        telepon = input_teks("Nomor Telepon: ")

        if telepon.isdigit() and 10 <= len(telepon) <= 13:
            break

        print("Nomor telepon harus berupa 10 sampai 13 angka.")
    while True:
            gender = input("Jenis Kelamin (L/P): ").strip().upper()
    
            if gender == "L":
                gender = "Laki-laki"
                break
            elif gender == "P":
                gender = "Perempuan"
                break
            else:
                print("Pilihan tidak valid. Masukkan L atau P.")

    anggota[username] = {
        "password": password,
        "nama": nama,
        "gender": gender,
        "telepon": telepon
    }

    print("Akun berhasil dibuat. Anda masuk sebagai anggota.")
    menu_anggota(username)

def menu_admin():
    while True:
        print("\n========== MENU ADMIN ==========")
        print("1. Tambah Buku")
        print("2. Lihat Daftar Buku")
        print("3. Lihat Detail Buku")
        print("4. Ubah Data Buku")
        print("5. Hapus Buku")
        print("6. Lihat Daftar Anggota")
        print("7. Ubah Data Anggota")
        print("8. Hapus Anggota")
        print("9. Logout")

        pilihan = input_pilihan("Pilih menu: ",
        ("1", "2", "3", "4", "5", "6", "7", "8", "9")
        )

        if pilihan == "1":
            tambah_buku()
        elif pilihan == "2":
            tampilkan_daftar_buku()
        elif pilihan == "3":
            lihat_detail_buku()
        elif pilihan == "4":
            ubah_buku()
        elif pilihan == "5":
            hapus_buku()
        elif pilihan == "6":
            tampilkan_daftar_anggota()
        elif pilihan == "7":
            ubah_data_anggota()
        elif pilihan == "8":
            hapus_anggota()
        elif pilihan == "9":
            print("Anda telah logout.")
            break

def menu_anggota(username):
    while True:
        print("\n========== MENU ANGGOTA ==========")
        print("  Selamat Datang", anggota[username]["nama"])
        print("1. Lihat Daftar Buku")
        print("2. Lihat Detail Buku")
        print("3. Pinjam Buku")
        print("4. Kembalikan Buku")
        print("5. Riwayat Peminjaman")
        print("6. Logout")

        pilihan = input_pilihan("Pilih menu: ", ("1", "2", "3", "4", "5", "6"))

        if pilihan == "1":
            tampilkan_daftar_buku()
        elif pilihan == "2":
            lihat_detail_buku()
        elif pilihan == "3":
            pinjam_buku(username)
        elif pilihan == "4":
            kembalikan_buku(username)
        elif pilihan == "5":
            riwayat_peminjaman(username)
        elif pilihan == "6":
            print("Anda telah logout.")
            break

def input_teks(pesan):
    while True:
        teks = input(pesan).strip()

        if teks != "":
            return teks

        print("Input tidak boleh kosong!")

def input_angka(pesan, minimal=1):
    while True:
        try:
            angka = int(input(pesan))

            if angka >= minimal:
                return angka

            print(f"Angka minimal adalah {minimal}.")

        except ValueError:
            print("Input harus berupa angka bulat!")

def input_pilihan(pesan, pilihan_valid):
    while True:
        pilihan = input(pesan).strip()

        if pilihan in pilihan_valid:
            return pilihan

        print("Pilihan tidak tersedia. Silakan coba lagi.")

def tampilkan_daftar_buku():
    print("\n========== DAFTAR BUKU ==========")

    if not buku:
        print("Belum ada data buku.")
        return

    for kategori in sorted(kategori_buku):
        daftar_buku_kategori = []

        for kode, data in buku.items():
            if data["kategori"] == kategori:
                daftar_buku_kategori.append((kode, data))

        if daftar_buku_kategori:
            print(f"\nKategori: {kategori}")

            for kode, data in daftar_buku_kategori:
                print(f"  {kode} - {data['judul']}")

def lihat_detail_buku():
    tampilkan_daftar_buku()

    if not buku:
        return

    kode = input_teks("\nMasukkan kode buku: ").upper()

    if kode not in buku:
        print("Kode buku tidak ditemukan.")
        return

    data = buku[kode]

    print("\n========== DETAIL BUKU ==========")
    print("Kode     :", kode)
    print("Judul    :", data["judul"])
    print("Penulis  :", data["penulis"])
    print("Kategori :", data["kategori"])
    print("Stok     :", data["stok"])


def tambah_buku():
    print("\n========== TAMBAH BUKU ==========")

    kode = input_teks("Masukkan kode buku: ").upper()

    if kode in buku:
        print("--------------------------")
        print("Kode buku sudah digunakan.")
        return

    judul = input_teks("Masukkan judul buku: ")
    penulis = input_teks("Masukkan nama penulis: ")
    kategori = input_teks("Masukkan kategori buku: ")
    stok = input_angka("Masukkan jumlah stok: ", 0)

    buku[kode] = {
        "judul": judul,
        "penulis": penulis,
        "kategori": kategori,
        "stok": stok
    }

    kategori_buku.add(kategori)
    print("Buku berhasil ditambahkan.")

def ubah_buku():
    if not buku:
        print("Belum ada data buku.")
        return

    tampilkan_daftar_buku()
    kode = input_teks("\nMasukkan kode buku yang ingin diubah: ").upper()

    if kode not in buku:
        print("--------------------------")
        print("Kode buku tidak ditemukan.")
        return

    data = buku[kode]
    ada_perubahan = False

    print("Tekan Enter jika data tidak ingin diubah.")

    judul_baru = input(f"Judul baru [{data['judul']}]: ").strip()
    penulis_baru = input(f"Penulis baru [{data['penulis']}]: ").strip()
    kategori_baru = input(f"Kategori baru [{data['kategori']}]: ").strip()
    stok_baru = input(f"Stok baru [{data['stok']}]: ").strip()

    if judul_baru and judul_baru != data["judul"]:
        data["judul"] = judul_baru
        ada_perubahan = True

    if penulis_baru and penulis_baru != data["penulis"]:
        data["penulis"] = penulis_baru
        ada_perubahan = True

    if kategori_baru and kategori_baru != data["kategori"]:
        data["kategori"] = kategori_baru
        kategori_buku.add(kategori_baru)
        ada_perubahan = True

    if stok_baru:
        try:
            stok = int(stok_baru)

            if stok >= 0:
                if stok != data["stok"]:
                    data["stok"] = stok
                    ada_perubahan = True
            else:
                print("Stok tidak boleh negatif. Stok lama tetap digunakan.")

        except ValueError:
            print("Stok harus berupa angka bulat. Stok lama tetap digunakan.")

    if ada_perubahan:
        print("Data buku selesai diperbarui.")
    else:
        print("Tidak ada pembaruan.")

def hapus_buku():
    if not buku:
        print("Belum ada data buku.")
        return

    tampilkan_daftar_buku()
    print("\n========== HAPUS BUKU ==========")
    kode = input_teks("\nMasukkan kode buku yang ingin dihapus: ").upper()

    if kode not in buku:
        print("Kode buku tidak ditemukan.")
        return

    for transaksi in peminjaman:
            if transaksi["kode_buku"] == kode:
                print("Buku tidak bisa dihapus karena memiliki riwayat transaksi.")
                return

    konfirmasi = input_pilihan("Yakin ingin menghapus buku? (y/n): ",("y", "n"))

    if konfirmasi == "y":
        del buku[kode]
        print("Buku berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")

def tampilkan_daftar_anggota():
    print("\n========== DAFTAR ANGGOTA ==========")

    if not anggota:
        print("Belum ada anggota terdaftar.")
        return

    for username, data in anggota.items():
        print(
            f"{username} - {data['nama']} | "
            f"Gender: {data['gender']} | "
            f"Telepon: {data['telepon']}"
        )

def ubah_data_anggota():
    if not anggota:
        print("\nBelum ada anggota terdaftar.")
        return

    tampilkan_daftar_anggota()
    print("\n====== UBAH DATA ANGGOTA ======")
    username = input_teks("Masukkan username yang ingin diubah: ").upper()

    if username not in anggota:
        print("Username tidak ditemukan.")
        return

    data = anggota[username]
    ada_perubahan = False

    print("Tekan Enter jika data tidak ingin diubah.")

    while True:
        nama_baru = input(f"Nama baru [{data['nama']}]: ").strip()

        if nama_baru == "":
            break

        if nama_baru.replace(" ", "").isalpha():
            if nama_baru != data["nama"]:
                data["nama"] = nama_baru
                ada_perubahan = True
            break

        print("Nama hanya boleh berisi huruf dan spasi.")

    while True:
        gender_baru = input(
            f"Gender baru [{data['gender']}] (L/P): "
        ).strip().upper()

        if gender_baru == "":
            break

        if gender_baru == "L":
            gender_baru = "Laki-laki"
        elif gender_baru == "P":
            gender_baru = "Perempuan"
        else:
            print("Gender harus diisi L atau P.")
            continue

        if gender_baru != data["gender"]:
            data["gender"] = gender_baru
            ada_perubahan = True
        break

    while True:
        telepon_baru = input(
            f"Telepon baru [{data['telepon']}]: "
        ).strip()

        if telepon_baru == "":
            break

        if telepon_baru.isdigit() and 10 <= len(telepon_baru) <= 13:
            if telepon_baru != data["telepon"]:
                data["telepon"] = telepon_baru
                ada_perubahan = True
            break

        print("Nomor telepon harus berupa 10 sampai 13 angka.")

    password_baru = input(
        "Password baru (kosongkan jika tidak diubah): "
    )

    if password_baru and password_baru != data["password"]:
        data["password"] = password_baru
        ada_perubahan = True

    if ada_perubahan:
        print("Data anggota berhasil diperbarui.")
    else:
        print("Tidak ada pembaruan.")

def hapus_anggota():
    if not anggota:
            print("\nBelum ada anggota terdaftar.")
            return
    tampilkan_daftar_anggota()
    print("\n========== HAPUS ANGGOTA ==========")
    username = input_teks("Masukkan Username yang ingin dihapus: ").upper()

    if username not in anggota:
        print("Username tidak ditemukan.")
        return

    for transaksi in peminjaman:
        if transaksi["username"] == username:
            print("Anggota tidak bisa dihapus karena memiliki riwayat transaksi.")
            return

    konfirmasi = input_pilihan(
        "Yakin ingin menghapus anggota? (y/n): ",
        ("y", "n")
    )

    if konfirmasi == "y":
        del anggota[username]
        print("Anggota berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")

def pinjam_buku(username):

    tampilkan_daftar_buku()
    if not buku:
        return
    
    print("\n========== PINJAM BUKU ==========")

    kode_buku = input_teks("\nMasukkan kode buku yang ingin dipinjam: ").upper()

    if kode_buku not in buku:
        print("Kode buku tidak ditemukan.")
        return

    jumlah = input_angka("Masukkan jumlah buku yang ingin dipinjam: ", 1)

    if jumlah > buku[kode_buku]["stok"]:
        print("Jumlah yang dipinjam melebihi stok yang tersedia.")
        return

    nomor_transaksi = f"P{len(peminjaman) + 1:03d}"
    
    transaksi = {
        "nomor": nomor_transaksi,
        "username": username,
        "kode_buku": kode_buku,
        "jumlah": jumlah,
        "status": "Dipinjam"
    }

    peminjaman.append(transaksi)
    buku[kode_buku]["stok"] -= jumlah

    print("\n     Peminjaman berhasil")
    print("--------------------------------")
    print("Nomor transaksi:", nomor_transaksi)
    print("Nama anggota   :", anggota[username]["nama"])
    print("Judul buku     :", buku[kode_buku]["judul"])
    print("Jumlah         :", jumlah)

def kembalikan_buku(username):
    print("\n========== KEMBALIKAN BUKU ==========")

    sedang_dipinjam = [
        t for t in peminjaman
        if t["username"] == username and t["status"] == "Dipinjam"
    ]

    if not sedang_dipinjam:
        print("Anda tidak memiliki buku yang sedang dipinjam.")
        return

    print("Buku yang sedang Anda pinjam:")
    for t in sedang_dipinjam:
        print(f"  {t['nomor']} - {buku[t['kode_buku']]['judul']} "
              f"| Jumlah: {t['jumlah']}")

    nomor_transaksi = input_teks("\nMasukkan nomor transaksi: ").upper()

    for transaksi in peminjaman:
        if transaksi["nomor"] == nomor_transaksi:

            if transaksi["username"] != username:
                print("Nomor transaksi ini bukan milik Anda.")
                return

            if transaksi["status"] == "Dikembalikan":
                print("Buku pada transaksi ini sudah dikembalikan.")
                return

            kode_buku = transaksi["kode_buku"]
            jumlah = transaksi["jumlah"]

            buku[kode_buku]["stok"] += jumlah
            transaksi["status"] = "Dikembalikan"

            print("\n  Pengembalian buku berhasil")
            print("------------------------------")
            print("Nama Anggota:", anggota[username]["nama"])
            print("Judul buku  :", buku[kode_buku]["judul"])
            print("Jumlah      :", jumlah)
            return

    print("Nomor transaksi tidak ditemukan.")

def riwayat_peminjaman(username):
    print("\n========== RIWAYAT PEMINJAMAN ==========")

    ditemukan = False

    for transaksi in peminjaman:
        if transaksi["username"] == username:
            ditemukan = True
            kode_buku = transaksi["kode_buku"]

            print("Nama anggota:", anggota[username]["nama"])
            print("Nomor transaksi:", transaksi["nomor"])
            print("Judul buku     :", buku[kode_buku]["judul"])
            print("Jumlah         :", transaksi["jumlah"])
            print("Status         :", transaksi["status"])

    if not ditemukan:
        print("Anda tidak memiliki riwayat peminjaman.")

menu_awal()