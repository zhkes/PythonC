#2.5

is_it_rainy= True  # bool sadece 2 cevap vardır; true, false. bu tür cevaplara mantıksal değer denir.
is_it_sunnny= False

print(is_it_rainy)
print(is_it_sunnny)
print(type(is_it_rainy))

print('--------------------------------1')

a = True        # bool  true vs şeklinde yazarsan değişken adı sanar.
b = "True"     # str (metin!)

print(type(a))
print(type(b))

yas = 20
sinir = 18

print(yas > sinir)
print(yas >= 18)
print(yas == 21)

print('--------------------------------2')

# karşılaştırma soru sorar, çıktısı True ya da False olur
print(5<3)  # Küçük mü?
print(5>3)  # Büyük mü?
print(5==3)  #Eşit mi?
print(5!=3)  #Eşit Değil mi?
print(5<=3)  # Küçük Eşit mi?
print(5>=3)  # Büyük Eşit mi?

# *** "=" atama yapar, değer verir; "==" karşılaştırma yapar, eşit mi diye sorar.

print('--------------------------------3')

yas= 20
sinir= 18

print(yas > sinir)
print(yas >= 18)
print(yas == 21)

resit_mi = yas >= 18
print(resit_mi)

print('--------------------------------4')

print("apple"=="apple")
print("strawberry"=="Strawberry")
print("strawberry"!="Strawberry")

print('--------------------------------5')

print("a" < "k")  # Alfabe sırasına göre de karşılaştırma yapabiliriz.
print("elma" < "armut")

print('--------------------------------6')

print(5 == 5.0)
print("5" == 5) # Metin ile sayı hiçbir zaman eşit çıkmaz.

print(0.1 + 0.2 == 0.3)  # Floatların hassasiyet hatası yüzünden sonuç "False" çıkar.

print('--------------------------------7')

print("Python".startswith("Py"))  # "Bu metin Py ile mi başlıyor?"
print("Python".endswith("on"))  # "Bu metin on ile mi bitiyor?"
print("12345".isdigit())
print("abc".isdigit())  # "Bu metin sadece rakamlardan mı oluşuyor?"

print('--------------------------------8')

print("MANTIKSAL OPERATÖRLER")

print(True and True)  # mantıktaki ve işareti
print(True and False)
print(False and True)
print(False and False)

yas = 20
bilet_var = True
print(yas >= 18 and bilet_var)

print('--------------------------------9')

print(True or True)  #  mantıktaki veya işareti
print(True or False)
print(False or True)
print(False or False)

nakit_var = False
kart_var = True
print(nakit_var or kart_var)

print('--------------------------------10')

print(not True)
print(not False)

yagmurlu_mu = True
print(not yagmurlu_mu)

print('--------------------------------11')

yas = 25
ogrenci_mi = True
bilet_var = True

print(yas >= 18 and bilet_var)
print(yas < 18 or ogrenci_mi)
print(not ogrenci_mi)
print((yas >= 18 and bilet_var) or ogrenci_mi)

print('--------------------------------12')

print(bool(1))  #Değer "boş" ya da "sıfır" anlamı taşıyorsa False, aksi halde True sayılır.
print(bool(0))
print(bool(25))
print(bool(-3))
print(bool(0.0))
print(bool("Merhaba")) # metinlerin sonucu hep True çıkar
print(bool(""))

print('--------------------------------13')

print(True + True)
print(True + 1)  # Pythonda True değeri 0, False değeri 1 gibi davranır.
print(False + 5)
print(int(True))
print(int(False))
print(True * 10)

print('--------------------------------14')

soru1_dogru =True
soru2_dogru = False
soru3_dogru = True

dogru_sayisi = soru1_dogru + soru2_dogru + soru3_dogru
print("Doğru sayısı:", dogru_sayisi)

print('--------------------------------15')

# Mantıksal değerde de metinle sayıyı birleştiremezsin.

#sonuc = True , print("Sonuç: " + sonuc) --> Hata verir.

sonuc = True  # 1. yol
print("Sonuç:", sonuc)

print("Sonuç: " + str(sonuc))  #2.yol

print('--------------------------------16')

yas = 25
if yas>=18:
    print("reşitsin")
else:
    print("reşit değilsin")

print('--------------------------------17')

#MİNİ PROJE-1

# Kullanıcı girişi kontrolü

kayitli_ad = "ayse"
kayitli_sifre = "1234"

girilen_ad = "ayse"
girilen_sifre = "1234"

ad_dogru_mu = girilen_ad == kayitli_ad
sifre_dogru_mu = girilen_sifre == kayitli_sifre
giris_basarili = ad_dogru_mu and sifre_dogru_mu

print("Ad doğru mu:", ad_dogru_mu)
print("Şifre doğru mu:", sifre_dogru_mu)
print("Giriş başarılı mı:", giris_basarili)

print('--------------------------------18')

#MİNİ PROJE-2

vize=60
final=70
ortalama= (vize%40 + final%60)

gecti= ortalama >= 50
sinirda = ortalama>50 and ortalama<55
kaldi= ortalama <= 50

print('ortalama:', ortalama)
print('sinirda:', sinirda)
print("kaldınız:", kaldi)

if kaldi==True:
    print("Dersi tekrar alınız.")
else:
    print("Tebrikler, dersi geçtiniz.")








