#1
a=int(input("Son kiriting: "))
b=int(input("Son kiriting: "))
if a > b:
    print(f"{a} katta {b} dan.")
elif a < b:
    print(f"{b} katta {a} dan.")
else:
    print("sonlar teng")
#2
a=int(input("Yoshingizni kiriting: "))
if a>=18:
    print("Siz balog`ot yoshiga yetkansiz!")
else:
    print("Siz balog`ot yoshiga yetmagansiz!")
#3
a = int(input("Birinchi sonni kiriting: "))
b = int(input("Ikkinchi sonni kiriting: "))
if a>0 and b>0:
    print(True)
else:
    print(False)
#4
a=input("Ismingizni kiriting: ")
b=int(input("Yoshingizni kiriting: "))
a.capitalize
if a=="Ali" and b>=18:
    print("Xush kelibsiz,Ali!")
else:
    print("Kechirasiz sizga kirish mukin emas!")
#5
a=int(input("Son kiriting: "))
b=int(input("Son kiriting: "))
d=int(input("Son kiriting: "))
print("O`sha uchta sonning o`rtacha qiymati: ",(a+b+d)/2)