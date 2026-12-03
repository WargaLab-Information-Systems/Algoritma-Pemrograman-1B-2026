print("\n=== PROGRAM PENDATAAN INVENTARIS PC ===")
n = int(input("Masukkan jumlah PC yang ingin di data: "))
inventaris = []

# Input data tanpa validasi tipe data RAM
for i in range(n):
  print(f"\nData PC ke-{i+1}:")
  nama_pc = input("Masukkan Nama PC: ").strip()
  status_pc = input("Masukkan Status (Normal/Rusak): ").strip()
  ram_pc = input("Masukkan Kapasitas RAM (GB) [Boleh masukkan teks]: ").strip()
  inventaris.append([nama_pc, status_pc, ram_pc])


# Fungsi kustom untuk evaluasi kelayakan
def evaluasi_pc(status, ram):
  # Jika ram berupa huruf/teks (misal 'Delapan'), int(ram) akan memicu ValueError
  if status.lower() == "normal" and int(ram) >= 8:
    return "Layak"
  else:
    return "Tidak Layak"


print("\n--- Hasil Evaluasi Kelayakan Inventaris PC ---")
for pc in inventaris:
  nama, status, ram = pc[0], pc[1], pc[2]
  try:
    kelayakan = evaluasi_pc(status, ram)
  except (ValueError, TypeError):
    kelayakan = "Format RAM Kacau"

  # Cetak murni melalui manipulasi string sesuai format yang diminta
  print(f'{{ "PC": "{nama}", "Status": "{kelayakan}" }}')