 print("\n=== PROGRAM PENJADWALAN SHIFT ASISTEN LAB ===") 
 
# 1. Input asisten awal (dikunci dalam tuple) 
temp_asisten = [] 
while True: 
  nama = input("Masukkan nama asisten awal (ketik 'cukup' untuk berhenti): ").strip() 
  if nama.lower() == "cukup": 
    break 
  temp_asisten.append(nama) 
asisten_awal = tuple(temp_asisten) 
 
# 2. Input asisten tambahan dan gabungkan ke wadah baru 
tambahan = input("Masukkan satu nama asisten tambahan yang mendadak bergabung: ").strip() 
asisten_akhir = asisten_awal + (tambahan,) 
 
# 3. Input hari tugas (dikunci dalam tuple) 
temp_hari = [] 
while True: 
  hari = input("Masukkan nama hari tugas (ketik 'cukup' untuk berhenti): ").strip() 
  if hari.lower() == "cukup": 
    break 
  temp_hari.append(hari) 
daftar_hari = tuple(temp_hari) 
 
# Input pengecualian shift 
print("\n--- Pengaturan Pengecualian Shift ---") 
asisten_kecuali = input("Masukkan nama asisten pengecualian: ").strip() 
hari_kecuali = input("Masukkan hari pengecualian: ").strip() 
 
print("\n--- Daftar Kombinasi Shift yang Berhasil Dibuat ---") 
for asisten in asisten_akhir: 
  for hari in daftar_hari: 
    # Lewati kombinasi jika cocok dengan data pengecualian 
 
    if asisten == asisten_kecuali and hari == hari_kecuali: 
      continue 
    print(f"Shift -> Asisten: {asisten} | Hari: {hari}") 