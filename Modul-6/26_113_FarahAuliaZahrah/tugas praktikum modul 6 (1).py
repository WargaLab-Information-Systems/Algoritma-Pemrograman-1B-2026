print("=== PROGRAM KLUB ROBOTIKA ===")
daftar_anggota = []

# Input data berulang hingga mengetik "selesai"
while True:
  nama = input("Masukkan nama calon anggota (ketik 'selesai' untuk berhenti): ").strip()
  if nama.lower() == "selesai":
    break
  daftar_anggota.append(nama)

print("\n--- Evaluasi Daftar Anggota ---")
evaluasi = []
for nama in daftar_anggota:
  if nama.lower() == "admin" or len(nama) < 4:
    evaluasi.append((nama, "Tidak Valid"))
  else:
    evaluasi.append((nama, "Valid"))

for nama, status in evaluasi:
  print(f"Nama: {nama} -> Status: {status}")

# Menghapus penyusup dengan penanganan error (agar tidak crash)
penyusup = input("\nMasukkan nama spesifik yang dicurigai sebagai penyusup untuk dihapus: ").strip()
try:
  daftar_anggota.remove(penyusup)
  print(f"Berhasil menghapus '{penyusup}' dari sistem.")
except ValueError:
  print(f"Peringatan: Nama '{penyusup}' tidak ditemukan di dalam pendaftaran.")

print("\n Daftar Anggota Akhir:", daftar_anggota)