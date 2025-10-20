setoran1 = int(input("Masukan Setoran 1 : "))
setoran2 = int(input("Masukan Setoran 2 : "))
setoran3 = int(input("Masukan Setoran 3 : "))

if (setoran1 <=0 or setoran2 <=0 or setoran3 <=0):
    print("Input tidak valid")
else:
    print("Aman")

total = setoran1 + setoran2 + setoran3

if total < 300000  :
    print(f"{total} Rendah")
elif total < 600000:
    print(f"{total} Sedang")
elif total >= 600000:
    print(f"{total} Tinggi")
else :
    print(f"{total}")