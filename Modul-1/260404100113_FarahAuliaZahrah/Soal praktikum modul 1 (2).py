import math 

print("=== Program Hitung Volume Kerucut ===")

r = float(input("Masukkan jari-jari alas (cm): "))
t = float(input("Masukkan tinggi kerucut (cm): "))

volume = (1/3) * math.pi * (r ** 2) * t

print("\n--- Hasil Perhitungan ---")
print(f"Jari-jari alas : {r} cm")
print(f"Tinggi kerucut : {t} cm")
print(f"Volume kerucut : {volume:.2f} cm^3")
