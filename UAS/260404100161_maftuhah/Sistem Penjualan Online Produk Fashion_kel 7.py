# =====================================================================
# 🛍️ VELOURA FASHION STORE - SISTEM PENJUALAN ONLINE (ADMIN & USER)
# =====================================================================

# ---  VARIABEL, TUPLE, SET, LIST & DICTIONARY ---
nama_toko = "VELOURA FASHION STORE"
biaya_ongkir = 15000
batas_gratis_ongkir = 400000
promo_aktif = True
status_pesanan_baku = ("Menunggu Konfirmasi", "Dikemas", "Dikirim", "Selesai")

# Data statis / tidak diubah selama program jalan
ukuran_baku = ("S", "M", "L", "XL")
metode_bayar_baku = ("Transfer Bank", "E-Wallet", "COD")

# [DICTIONARY] Key = username, Value = dict detail akun (role admin & user)
akun_pengguna = {
    "admin": {"password": "123", "nama": "Pemilik Veloura", "role": "admin"},
    "maftuhah": {"password": "123", "nama": "Maftuhah", "role": "user"},
    "farah": {"password": "456", "nama": "Fara", "role": "user"},
}

# [DICTIONARY + SET] Key = kode produk, Value = dict info & set warna unik
katalog_produk = {
    "F01": {"nama": "Kemeja Linen Oversize", "harga": 145000, "stok": 10, "warna": {"Putih", "Cream", "Sage"}},
    "F02": {"nama": "Celana Pleats Highwaist", "harga": 165000, "stok": 8, "warna": {"Hitam", "Cream", "Mocca"}},
    "F03": {"nama": "Outer Knit Cardigan", "harga": 185000, "stok": 6, "warna": {"Sage", "Mocca", "Abu"}},
    "F04": {"nama": "Satin Midi Skirt", "harga": 155000, "stok": 7, "warna": {"Hitam", "Champagne", "Sage"}},
}

# [SET] Operasi union, intersection, dan difference untuk data unik
warna_koleksi_a = {"Putih", "Cream", "Sage", "Hitam"}
warna_koleksi_b = {"Hitam", "Mocca", "Abu", "Champagne"}
semua_warna = warna_koleksi_a.union(warna_koleksi_b)
warna_bersama = warna_koleksi_a.intersection(warna_koleksi_b)
warna_tambahan = warna_koleksi_b.difference(warna_koleksi_a)

# [LIST] Penyimpanan dinamis (bisa ditambah/diubah/dihapus)
keranjang = []
riwayat_transaksi = []

# --- FUNGSI BANTUAN, LAMBDA, REKURSI & POLA ---
# [Fungsi anonim satu ekspresi untuk hitung diskon
hitung_diskon = lambda subtotal, persen: int(subtotal * (persen / 100))

# [REKURSI] Memanggil diri sendiri hingga mencapai base case (pangkat <= 0)
def hitung_pangkat_bonus(angka, pangkat):
    if pangkat <= 0:
        return 1
    return angka * hitung_pangkat_bonus(angka, pangkat - 1)

# [NESTED LOOP] Perulangan luar (baris) & dalam (kolom) membentuk pola garis
def pola_pembuka(baris_maks=2, lebar=50):
    for baris in range(baris_maks):
        for _ in range(lebar):
            print("=" if baris == 0 else "-", end="")
        print()

# [TRY-EXCEPT & VALIDASI INPUT] Menjaga agar input huruf tidak bikin crash
def input_angka(pesan, minimal=None, maksimal=None):
    while True:
        teks = input(pesan).strip()
        try:
            angka = int(teks)
            if minimal is not None and angka < minimal:
                print(f"⚠️ Angka minimal {minimal}.")
                continue
            if maksimal is not None and angka > maksimal:
                print(f"⚠️ Angka maksimal {maksimal}.")
                continue
            return angka
        except ValueError:
            print("⚠️ Input harus berupa angka bulat!")

def konfirmasi_ya_tidak(pesan):
    while True:
        jawab = input(pesan).strip().lower()
        if jawab in ("y", "ya"):
            return True
        elif jawab in ("n", "tidak"):
            return False
        else:
            print("⚠️ Ketik 'y' atau 'n'.")

# --- AUTENTIKASI LOGIN (2 ROLE: ADMIN & USER) ---
def login():
    pola_pembuka(2, 50)
    print(f"🔐 LOGIN - {nama_toko}")
    pola_pembuka(2, 50)

    percobaan = 0
    while percobaan < 3:
        username = input("👤 Username : ").strip()
        password = input("🔑 Password : ").strip()
        if not username or not password:
            percobaan += 1
            print(f"⚠️ Username/password tidak boleh kosong! Sisa percobaan: {3 - percobaan}")
            continue
        if username in akun_pengguna and akun_pengguna[username]["password"] == password:
            user = akun_pengguna[username]
            label_role = "ADMIN TOKO" if user["role"] == "admin" else "CUSTOMER"
            print(f"✅ Login berhasil! Selamat datang, {user['nama']} ({label_role}).")
            return username, user
        percobaan += 1
        print(f"⚠️ Login gagal! Sisa percobaan: {3 - percobaan}")

    print("🔐 Batas percobaan login habis. Akses ditolak.")
    return None, None

# --- [CRUD: READ] TAMPILKAN PRODUK ---
def lihat_produk():
    print(f"\n🛍️ --- DAFTAR PRODUK {nama_toko} ---")
    print(f"📏 Ukuran tersedia : {', '.join(ukuran_baku)}")
    print(f"🎨 Semua warna     : {', '.join(sorted(semua_warna))}")
    print(f"✨ Warna sama      : {', '.join(sorted(warna_bersama))}")
    print(f"🆕 Warna baru      : {', '.join(sorted(warna_tambahan))}")
    print("-" * 65)

    if not katalog_produk:
        print("📭 Produk masih kosong.")
        return

    # [INDEXING & SLICING LIST] Highlight produk unggulan dari urutan katalog
    daftar_kode = list(katalog_produk.keys())
    kode_utama = daftar_kode[0]
    produk_utama = katalog_produk[kode_utama]
    print(f"⭐ Produk unggulan : [{kode_utama}] {produk_utama['nama']} (Rp{produk_utama['harga']:,})")
    print(f"🔥 Rekomendasi     : {', '.join(daftar_kode[:2])}")
    print("-" * 65)

    for kode, data in katalog_produk.items():
        warna_teks = ", ".join(sorted(data["warna"]))
        status_stok = "Tersedia" if data["stok"] > 0 else "Habis"
        print(f"🏷️ [{kode}] {data['nama']} | Rp{data['harga']:,} | Stok: {data['stok']} ({status_stok}) | Warna: {warna_teks}")


# --- [CRUD ADMIN: CREATE, UPDATE, DELETE, LAPORAN & STATUS PESANAN] ---
def tambah_produk():
    # [CRUD: CREATE] Menambah key-value baru ke dictionary katalog_produk
    print("\n➕ --- TAMBAH PRODUK (CREATE) ---")
    while True:
        kode = input("🏷️ Kode produk baru (contoh: F05, atau 'batal'): ").strip().upper()
        if kode == "BATAL":
            print("↩️ Penambahan produk dibatalkan.")
            return
        if not kode or kode in katalog_produk:
            print("⚠️ Kode kosong atau sudah terdaftar.")
            continue
        break

    while True:
        nama = input("🛍️ Nama produk: ").strip()
        if nama:
            break
        print("⚠️ Nama produk tidak boleh kosong.")

    harga = input_angka("💰 Harga (Rp, min 1000): ", minimal=1000)
    stok = input_angka("📦 Stok awal (min 0): ", minimal=0)
    warna_input = input("🎨 Pilihan warna (pisah koma, contoh: Navy, Cream): ").strip()
    warna_set = {w.strip().title() for w in warna_input.split(",") if w.strip()}
    if not warna_set:
        warna_set = {"Default"}
        pass  # [PASS] Placeholder blok kosong yang valid secara sintaks

    katalog_produk[kode] = {"nama": nama, "harga": harga, "stok": stok, "warna": warna_set}
    semua_warna.update(warna_set)
    print(f"✅ Produk [{kode}] {nama} berhasil ditambahkan!")

def hapus_produk():
    # [CRUD: DELETE] Menghapus item dictionary menggunakan pernyataan del
    print("\n🗑️ --- HAPUS PRODUK (DELETE) ---")
    lihat_produk()
    if not katalog_produk:
        return
    kode = input("\n🏷️ Masukkan kode produk yang dihapus: ").strip().upper()
    try:
        nama_item = katalog_produk[kode]["nama"]
    except KeyError:
        print("❌ Kode produk tidak ditemukan.")
        return
    if konfirmasi_ya_tidak(f"⚠️ Hapus [{kode}] {nama_item}? (y/n): "):
        del katalog_produk[kode]
        print(f"✅ Produk [{kode}] berhasil dihapus.")
    else:
        print("↩️ Penghapusan dibatalkan.")

def lihat_laporan_omzet():
    print("\n📊 --- LAPORAN OMZET ---")
    if not riwayat_transaksi:
        print("📭 Belum ada transaksi selesai.")
        print(f"🔢 Info perhitungan rekursi (2^3) : {hitung_pangkat_bonus(2, 3)}")
        return

    total_omzet = sum(trx["total_bayar"] for trx in riwayat_transaksi)
    total_qty = sum(trx["jumlah_item"] for trx in riwayat_transaksi)
    for idx, trx in enumerate(riwayat_transaksi, start=1):
        print(f"🧾 {idx}. Pembeli: {trx['pembeli']} | Item: {trx['jumlah_item']} | Bayar: {trx['metode_bayar']} | Status: {trx['status']} | Total: Rp{trx['total_bayar']:,}")

    # [OPERATOR ARITMATIKA] Pembagian rata-rata & modulus sisa bagi
    rata_rata = total_omzet / len(riwayat_transaksi)
    sisa_ribuan = total_omzet % 1000
    print("-" * 55)
    print(f"📦 Total transaksi      : {len(riwayat_transaksi)}")
    print(f"🛍️ Total item           : {total_qty}")
    print(f"💰 Total omzet          : Rp{total_omzet:,}")
    print(f"📈 Rata-rata order      : Rp{rata_rata:,.0f}")
    print(f"🔢 Sisa bagi 1000       : Rp{sisa_ribuan:,}")
    print(f"🔢 Hitungan rekursi 2^3 : {hitung_pangkat_bonus(2, 3)}")

def kelola_status_pesanan():
    print("\n🚚 --- KELOLA STATUS PESANAN ---")
    if not riwayat_transaksi:
        print("📭 Belum ada pesanan masuk.")
        return
    for idx, trx in enumerate(riwayat_transaksi, start=1):
        print(f"🧾 {idx}. Pembeli: {trx['pembeli']} | Item: {trx['jumlah_item']} | Total: Rp{trx['total_bayar']:,} | Status: [{trx['status']}]")

    if konfirmasi_ya_tidak("\n🔄 Ubah status pesanan? (y/n): "):
        no_trx = input_angka("Pilih nomor pesanan: ", minimal=1, maksimal=len(riwayat_transaksi))
        for idx_st, st in enumerate(status_pesanan_baku, start=1):
            print(f"{idx_st}. {st}")
        pilih_st = input_angka("Pilih status (1-4): ", minimal=1, maksimal=len(status_pesanan_baku))
        # [CRUD: UPDATE] Mengubah status pesanan pada dictionary transaksi
        riwayat_transaksi[no_trx - 1]["status"] = status_pesanan_baku[pilih_st - 1]
        print(f"✅ Status pesanan #{no_trx} diubah menjadi '{status_pesanan_baku[pilih_st - 1]}'.")

def menu_admin(data_user):
    while True:
        pola_pembuka(2, 50)
        print(f"🛍️ {nama_toko} - DASHBOARD ADMIN ({data_user['nama']})")
        pola_pembuka(2, 50)
        print("1. 🛍️ Lihat Produk\n2. ➕ Tambah Produk\n3. 🗑️ Hapus Produk\n4. 📊 Laporan Omzet\n5. 🚚 Kelola Status Pesanan\n6. 🚪 Logout")
        pilih = input("\n👉 Pilih menu: ").strip()
        if pilih == "1":
            lihat_produk()
        elif pilih == "2":
            tambah_produk()
        elif pilih == "3":
            hapus_produk()
        elif pilih == "4":
            lihat_laporan_omzet()
        elif pilih == "5":
            kelola_status_pesanan()
        elif pilih == "6":
            print("🚪 Logout dari akun admin...")
            break
        else:
            print("⚠️ Pilihan tidak valid.")


# --- [CRUD CUSTOMER: BELI PRODUK & RIWAYAT PESANAN] ---
def hitung_tagihan(items):
    subtotal = sum(item["harga"] * item["qty"] for item in items)
    total_qty = sum(item["qty"] for item in items)

    # [IF-ELIF-ELSE BERSARANG] Penentuan diskon bertingkat
    if promo_aktif:
        if subtotal >= 500000:
            persen = 20
        elif subtotal >= 300000:
            persen = 10
        elif subtotal >= 150000:
            persen = 5
        else:
            persen = 0
    else:
        persen = 0

    potongan = hitung_diskon(subtotal, persen)
    setelah_diskon = subtotal - potongan
    # [IF TERNARY] Ekspresi kondisi satu baris untuk menentukan ongkir
    ongkir = 0 if (setelah_diskon >= batas_gratis_ongkir or setelah_diskon == 0) else biaya_ongkir
    return subtotal, total_qty, persen, potongan, ongkir, setelah_diskon + ongkir

def beli_produk(data_user):
    # [CRUD: CREATE] Menambah item ke list keranjang lalu memproses checkout
    keranjang.clear()
    lihat_produk()
    if not katalog_produk:
        return

    while True:
        kode = input("\n🏷️ Masukkan kode produk yang ingin dibeli: ").strip().upper()
        if kode not in katalog_produk:
            print("❌ Kode produk tidak tersedia.")
            continue
        produk = katalog_produk[kode]
        if produk["stok"] <= 0:
            print("❌ Stok produk sedang habis.")
            if not konfirmasi_ya_tidak("Pilih produk lain? (y/n): "):
                return
            continue

        while True:
            ukuran = input(f"📏 Pilih ukuran {ukuran_baku}: ").strip().upper()
            if ukuran in ukuran_baku:
                break
            print("⚠️ Ukuran tidak tersedia.")

        daftar_warna = sorted(produk["warna"])
        while True:
            warna = input(f"🎨 Pilih warna ({', '.join(daftar_warna)}): ").strip().title()
            if warna in produk["warna"]:
                break
            print("⚠️ Warna tidak tersedia untuk produk ini.")

        qty = input_angka(f"🛒 Jumlah beli (stok {produk['stok']}): ", minimal=1, maksimal=produk["stok"])
        produk["stok"] -= qty

        sudah_ada = False
        for item in keranjang:
            if item["kode"] == kode and item["ukuran"] == ukuran and item["warna"] == warna:
                item["qty"] += qty
                sudah_ada = True
                break
        if not sudah_ada:
            keranjang.append({"kode": kode, "nama": produk["nama"], "ukuran": ukuran, "warna": warna, "harga": produk["harga"], "qty": qty})

        print(f"✅ {qty}x {produk['nama']} ({ukuran}, {warna}) ditambahkan.")
        if not konfirmasi_ya_tidak("➕ Tambah produk lain? (y/n): "):
            break

    if not keranjang:
        return

    subtotal, total_qty, persen, potongan, ongkir, total_bayar = hitung_tagihan(keranjang)
    print("\n💳 Pilih Metode Pembayaran:")
    for idx, metode in enumerate(metode_bayar_baku, start=1):
        print(f"{idx}. {metode}")
    pilih_metode = input_angka("👉 Pilih metode (1-3): ", minimal=1, maksimal=len(metode_bayar_baku))
    metode_dipilih = metode_bayar_baku[pilih_metode - 1]
    status_awal = status_pesanan_baku[0]

    pola_pembuka(2, 50)
    print(f"🧾 STRUK PEMBELIAN - {nama_toko}\n👤 Pembeli : {data_user['nama']}\n💳 Metode  : {metode_dipilih}\n📦 Status  : {status_awal}")
    print("-" * 50)
    for item in keranjang:
        print(f"🛍️ - {item['nama']} ({item['ukuran']}, {item['warna']}) x{item['qty']}")
    print("-" * 50)
    print(f"💰 Subtotal     : Rp{subtotal:,}\n🏷️ Diskon ({persen}%) : -Rp{potongan:,}\n🚚 Ongkir       : Rp{ongkir:,}\n💵 TOTAL BAYAR  : Rp{total_bayar:,}")
    pola_pembuka(2, 50)

    if not konfirmasi_ya_tidak("💳 Lanjutkan checkout? (y/n): "):
        # [CRUD: DELETE] Mengembalikan stok jika checkout dibatalkan
        for item in keranjang:
            if item["kode"] in katalog_produk:
                katalog_produk[item["kode"]]["stok"] += item["qty"]
        keranjang.clear()
        print("↩️ Pembelian dibatalkan, stok dikembalikan.")
        return

    riwayat_transaksi.append({"pembeli": data_user["nama"], "jumlah_item": total_qty, "metode_bayar": metode_dipilih, "total_bayar": total_bayar, "status": status_awal})
    keranjang.clear()
    print(f"✅ Pesanan berhasil dibuat! Status saat ini: '{status_awal}'.")

def lihat_riwayat_pesanan(data_user):
    print(f"\n📦 --- RIWAYAT PESANAN ({data_user['nama']}) ---")
    pesanan_saya = [trx for trx in riwayat_transaksi if trx["pembeli"] == data_user["nama"]]
    if not pesanan_saya:
        print("📭 Kamu belum memiliki riwayat pesanan.")
        return
    for idx, trx in enumerate(pesanan_saya, start=1):
        print(f"🧾 {idx}. Item: {trx['jumlah_item']} | Bayar: {trx['metode_bayar']} | Total: Rp{trx['total_bayar']:,} | Status: [{trx['status']}]")

def menu_customer(data_user):
    while True:
        pola_pembuka(2, 50)
        print(f"🛍️ {nama_toko} - MENU CUSTOMER ({data_user['nama']})")
        pola_pembuka(2, 50)
        print("1. 🛍️ Lihat Produk\n2. 🛒 Beli Produk\n3. 📦 Riwayat Pesanan\n4. 🚪 Logout")
        pilih = input("\n👉 Pilih menu: ").strip()
        if pilih == "1":
            lihat_produk()
        elif pilih == "2":
            beli_produk(data_user)
        elif pilih == "3":
            lihat_riwayat_pesanan(data_user)
        elif pilih == "4":
            print("🚪 Logout dari akun customer...")
            break
        else:
            print("⚠️ Pilihan tidak valid.")

def main():
    while True:
        pola_pembuka(2, 50)
        print(f"✨ SELAMAT DATANG DI {nama_toko} ✨")
        pola_pembuka(2, 50)
        print("1. 🔐 Login\n2. 🚪 Keluar")
        opsi = input("👉 Pilih opsi (1/2): ").strip()
        if opsi == "1":
            _, data_user = login()
            if data_user is not None:
                if data_user["role"] == "admin":
                    menu_admin(data_user)
                elif data_user["role"] == "user":
                    menu_customer(data_user)
        elif opsi == "2":
            print(f"👋 Terima kasih telah berbelanja di {nama_toko}. Sampai jumpa!")
            break
        else:
            print("⚠️ Masukkan 1 atau 2.")


main()