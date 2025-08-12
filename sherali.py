#Birinchisi
son = int(input("Son kiriting: "))

if son > 0:
    print("Bu musbat son.")
elif son < 0:
    print("Bu manfiy son.")
else:
    print("Bu 0.")



#ikkinchisi
yosh = int(input("Yoshingizni kiriting: "))

if yosh <= 6:
    print("Siz detski sz.")
elif yosh <= 16:
    print("Siz kattasz.")
elif yosh <= 22:
    print("Siz adult siz.")
else:
    print("Siz ishlaysiz.")



#uchinchisi
a = int(input("1-sonni kiriting: "))
b = int(input("2-sonni kiriting: "))

if a > b:
    print("1-son katta:", a)
elif b > a:
    print("2-son katta:", b)
else:
    print("Ikkala son teng.")



#tortinchsi
baho = int(input("Baho kiriting (1-5): "))

if baho == 5:
    print("A'lo")
elif baho == 4:
    print("ortacha")
elif baho == 3:
    print("Qoniqarli")
elif baho == 2:
    print("ikkichi")
elif baho == 1:
    print("how could you")
else:
    print("bunday baho yo\'q")



#beshinchisi
login = input("Login kiriting: ")
parol = input("Parol kiriting: ")

if login == "admin" and parol == "1234":
    print("Xush kelibsiz!")
else:
    print("Login yoki parol noto‘g‘ri.")