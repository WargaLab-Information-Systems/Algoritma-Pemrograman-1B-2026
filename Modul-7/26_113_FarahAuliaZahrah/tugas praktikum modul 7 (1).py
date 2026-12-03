def todo_list_program():
    todo_dict = {}
    
    while True:
        print("\n=== MENU TO-DO LIST ===")
        print("1. Tambah tugas")
        print("2. Tampilkan semua tugas")
        print("3. Tandai tugas selesai")
        print("4. Hapus tugas")
        print("5. Tampilkan statistik tugas")
        print("6. Keluar")
        
        pilihan = input("Pilih menu (1-6): ")
        
        if pilihan == "1":
            nama_tugas = input("Masukkan nama tugas: ").strip()
            if not nama_tugas:
                print("Nama tugas tidak boleh kosong!")
                continue
            if nama_tugas in todo_dict:
                print("Tugas sudah ada dalam daftar!")
            else:
                todo_dict[nama_tugas] = "Belum Selesai"
                print(f"Tugas '{nama_tugas}' berhasil ditambahkan.")
                
        elif pilihan == "2":
            if not todo_dict:
                print("Daftar tugas masih kosong.")
            else:
                print("\nDaftar Tugas: ")
                for tugas, status in todo_dict.items():
                    print(f"- {tugas} : [{status}]")
                    
        elif pilihan == "3":
            nama_tugas = input("Masukkan nama tugas yang ingin ditandai selesai: ").strip()
            try:
                if nama_tugas in todo_dict:
                    todo_dict[nama_tugas] = "Selesai"
                    print(f"Tugas '{nama_tugas}' diubah menjadi selesai.")
                else:
                    raise KeyError(f"Tugas '{nama_tugas}' tidak ditemukan.")
            except KeyError as e:
                print(f"Error: {e}")
                
        elif pilihan == "4":
            nama_tugas = input("Masukkan nama tugas yang ingin dihapus: ").strip()
            try:
                if nama_tugas in todo_dict:
                    del todo_dict[nama_tugas]
                    print(f"Tugas '{nama_tugas}' berhasil dihapus.")
                else:
                    raise KeyError(f"Tugas 'nama_tugas' tidak ditemukan.")
            except KeyError as e:
                print(f"Error: {e}")
                
        elif pilihan == "5":
            selesai = list(todo_dict.values()).count("Selesai")
            belum = list(todo_dict.values()).count("Belum Selesai")
            print(f"\n Jumlah tugas selesai: {selesai}")
            print(f"Jumlah tugas belum selesai: {belum}")
            
        elif pilihan == "6":
            print("Keluar dari program To-Do List.")
            break
        else:
            print("Pilihan tidak valid, silahkan coba lagi.")
            
todo_list_program()