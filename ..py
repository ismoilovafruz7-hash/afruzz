for son in range(1, 21, 2):
    print(son)
raqam1=int(input("son yozing: "))
raqam2=int(input("son yozing: "))
raqam3=int(input("son yozing: "))
raqam4=int(input("son yozing: "))
raqam5=int(input("son yozing: "))
print(raqam1+raqam2+raqam3+raqam4+raqam5)
matn = "Salom, dunyo!"
unli_harflar = "aeiouAEIOU"
for harf in matn:
    if harf in unli_harflar:
        print(harf)
son = int(input("Son kiriting: "))
faktorial = 1

for i in range(1, son + 1):
    faktorial *= i

print(f"{son} sonining faktoriali: {faktorial}")

royxat = [-5, 3, 0, 7, -2, 10, -1]
for son in royxat:
    if son > 0:
        print(son)