def webinar_program():
    print("=== PROGRAM OPERASI HIMPUNAN WEBINAR ===")
    
    # Input data lewat pengguna (dipisahkan dengan koma)
    undangan_input = input("Masukkan nama-nama daftar undangan (pisahkan koma): ")
    daftar_undangan = set([nama.strip() for nama in undangan_input.split(",") if nama.strip()])

    webinar_a_input = input("Masukkan nama peserta Webinar A (pisahkan koma): ")
    peserta_a = set([nama.strip() for nama in webinar_a_input.split(",") if nama.strip()])

    webinar_b_input = input("Masukkan nama peserta Webinar B (pisahkan koma): ")
    peserta_b = set([nama.strip() for nama in webinar_b_input.split(",") if nama.strip()])

    # Operasi Himpunan
    # 1. Semua peserta dari kedua webinar (Gabungan / Union)
    semua_peserta = peserta_a.union(peserta_b)

    # 2. Peserta yang hadir di keduanya (Irisan / Intersection)
    hadir_keduanya = peserta_a.intersection(peserta_b)

    # 3. Peserta yang hanya hadir di salah satu webinar (Symmetric Difference)
    hanya_satu = peserta_a.symmetric_difference(peserta_b)

    # 4. Nama undangan yang tidak hadir di webinar mana pun (Difference)
    tidak_hadir = daftar_undangan.difference(semua_peserta)

    # Tampilkan Hasil
    print("\n--- HASIL ANALISIS HIMPUNAN WEBINAR ---")
    print(f"1. Semua peserta dari kedua webinar (Union): {semua_peserta}")
    print(f"2. Peserta yang hadir di kedua webinar (Intersection): {hadir_keduanya}")
    print(f"3. Peserta yang hanya hadir di salah satu webinar (Symmetric Difference): {hanya_satu}")
    print(f"4. Undangan yang tidak hadir di webinar mana pun (Difference): {tidak_hadir}")

webinar_program()