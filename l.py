son1=int(input("1-sonni kiriting: "))
if son1>0:
    print("Soningiz musbat")
elif son1<0:
    print("Soningiz manfiy")
elif son1==0:
    print(0)
yosh=int(input("Yoshingizni kiriting: "))
if yosh>18:
    print("Bolog'ot yoshiga yetibsiz!")
elif yosh<18:
    print("Ulg'ay")
elif yosh==16:
    print("Pasport ol!")
else:
    print("Hali jijinasan!")
son1=int(input("Birorta son kiriting: "))
son2=int(input("Birorta son kiriting: "))
if son1>son2:
    print("1-soningiz katta")
elif son2>son1:
    print("2-soningiz katta")
else:
    print("Soningiz teng")
baho=int(input("Bahoingizni bering: "))
if baho==5:
    print("A'lo")
elif baho==4:
    print("yaxshi")
elif baho==3:
    print("Harakat qil!")
elif baho==2:
    print("Juda past")
else:
    print("2 dan 5 gacha baho kiriting")
login=input("Loginingizni kiriting: ")
parol=int(input("Parolingizni kiriting: "))
correct_login="Azizbek"
correct_parol=123456789
if login==correct_login and parol==correct_parol:
    print("Xush kelibsiz!") 
else:
    print("Notog'ri")