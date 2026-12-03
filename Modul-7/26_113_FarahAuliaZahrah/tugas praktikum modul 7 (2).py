def playlist_program():
    playlists = {}
    
    while True:
        print("\n=== MENU PENGELOLA PLAYLIST MUSIK ===")
        print("1. Buat playlist baru")
        print("2. Tambah lagu ke playlist")
        print("3. Tampilkan semua Playlist & Lagu")
        print("4. Cari lagu")
        print("5. Hapus lagu dari playlist")
        print("6. Hapus playlist")
        print("7. Keluar")
        
        pilihan = input("Pilih menu (1-7): ")
        
        if pilihan == "1":
            nama_pl = input("Masukkan nama playlist terbaru: ").strip()
            if not nama_pl:
                print("Nama playlist tidak boleh kosong!")
                continue
            if nama_pl in playlists:
                print("Playlist sudah ada!")
            else:
                playlists[nama_pl] = {}
                print(f"Playlist '{nama_pl} berhasil dibuat.")
                
        elif pilihan == "2":
            nama_pl = input("Masukkan nama playlist: ").strip()
            try:
                if nama_pl not in playlists:
                    raise KeyError(f"Playlist '{nama_pl}' tidak ditemukan")
                judul = input("Masukkan judul lagu: ").strip()
                penyanyi = input("Masukkan nama penyanyi: ")
                playlists[nama_pl][judul] = penyanyi
                print(f"Lagu '{judul}' oleh {penyanyi} berhasil ditambahkan ke '{nama_pl}'.")
            except KeyError as e:
                print(f"Error: {e}")
                
        elif pilihan == "3":
            if not playlists:
                print("Belum ada playlist.")
            else:
                print("\n Daftar playlist:")
                for pl, lagu_dict in playlists.items():
                    print(f"\n Playlist: {pl}")
                    if not lagu_dict:
                        print(" (Playlist kosong)")
                    else:
                        for jdl, pny in lagu_dict.items():
                            print(f" - {jdl} oleh {pny}")
                            
        elif pilihan == "4":
            cari_judul = input("Masukkan judul lagu yang dicari: ").strip()
            ditemukan = False
            for pl, lagu_dict in playlists.items():
                if cari_judul in lagu_dict:
                    print(f"Ditemukan! lagu '{cari_judul}' oleh {lagu_dict[cari_judul]} ada di playlist '{pl}'.")
                    ditemukan = True
                if not ditemukan:
                    print(f"Lagu '{cari_judul}' tidak ditemukan di playlist manapun.")
                    
        elif pilihan == "5":
            nama_pl = input("Masukkan nama playlist: ").strip()
            try:
                if nama_pl not in playlists:
                    raise KeyError(f"Playlist '{nama_pl}' tidak ditemukan.")
                judul = input("Masukkan judul lagu yang ingin dihapus: ").strip()
                if judul not in playlists[nama_pl]:
                    raise KeyError(f"Lagu '{judul}' tidak ditemukan di playlist '{nama_pl}'.")
                del playlists[nama_pl][judul]
                print(f"Lagu '{judul}' berhasil dihapus dari playlist '{nama_pl}'.")
            except KeyError as e:
                print(f"Error: {e}")
                
        elif pilihan == "6":
            nama_pl = input("Masukkan nama playlist yang ingin dihapus: ").strip()
            try:
                if nama_pl not in playlists:
                    raise KeyError(f"Playlist '{nama_pl}' tidak ditemukan.")
                del playlists[nama_pl]
                print(f"Playlist '{nama_pl}' berhasil dihapus.")
            except KeyError as e:
                print(f"Error: {e}")
                
        elif pilihan == "7":
            print("Keluar dari program Playlist Musik.")
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.")
                    
playlist_program()