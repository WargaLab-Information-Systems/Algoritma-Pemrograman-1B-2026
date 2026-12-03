print("=== Program Perencanaan Bensin Dimas ===")

jaraksatuarah = 100
konsumsiperliter = 40
sisabensin = 1.5 
hargaperliter = 10000

totaljarak = jaraksatuarah * 2 
totalkebutuhanbensin = totaljarak / konsumsiperliter
bensinyangharusdibeli = totalkebutuhanbensin - sisabensin 
totalbiaya = bensinyangharusdibeli * hargaperliter

print("\n--- RincianPerjalanan & Bensin ---")
print(f"Totaljarakpulang-pergi : {totaljarak} km")
print(f"Totalkebutuhanbahanbakar : {totalkebutuhanbensin} liter")
print(f"sisabahanbakarditangki : {sisabensin} liter")
print(f"jumlahbahanbakaryangharusdibeli : {bensinyangharusdibeli} liter")
print(f"Totalbiayapembelianbahanbakar : Rp{int(totalbiaya):,}".replace(",", "."))