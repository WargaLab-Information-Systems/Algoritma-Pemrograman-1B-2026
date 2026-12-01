
inventaris = []

jumlah = int(input("Masukkan jumlah PC: "))

for i in range(jumlah):
    print(f"\nData PC ke-{i+1}")

    nama = input("Nama PC: ")
    status = input("Status (Normal/Rusak): ")
    ram = input("Kapasitas RAM (GB): ")

    inventaris.append([nama, status, ram])


def evaluasi_pc(status, ram):
    if status.lower() == "normal" and int(ram) >= 8:
        return "Layak"
    else:
        return "Tidak Layak"


print("\nHasil Evaluasi Inventaris PC:")

for pc in inventaris:
    try:
        hasil = evaluasi_pc(pc[1], pc[2])
    except ValueError:
        hasil = "Format RAM Kacau"

    print('{ "PC": "' + pc[0] + '", "Status": "' + hasil + '" }')
