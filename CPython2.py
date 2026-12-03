#2.4

name1= "elon musk"
name2 = "elon musk"
country= 'USA' #pythonda çift tırnak ve tek tırnak aynıdır.

print(name1)
print(country)

print(name1==name2)

print(type(name2))
print(type(country))

print('--------------------------------')

#cumle = "Ali "merhaba" dedi" --> #YANLIŞ
print('Ali "merhaba" dedi.')  #DOĞRU

print('--------------------------------')

cumle= "Ali \"merhaba\" dedi." #\" demek "bu tırnak metnin bitişi değil, metnin içindeki bir karakter." Buna kaçış (escape) denir.
print(cumle)

print('--------------------------------')
#ÖZEL KARAKTERLER
print("hello \n world") # Alt satıra geçer
print("Name: \t Hilal") # Tab boşluğu bırakır
print("C:\\Users") # Bir tane ters bölü yazar
print("Ali \"dedi\"") # Çift tırnak yazar
print('Ali\'nin') # Tek tırnak yazar

print('--------------------------------')

siir = """Gel gör ki
Bu bir örnek
Çok satırlı metin"""  # """ veya ''' metni birden fazla satıra yayar. Üç tırnağın içinde Enter'a bastığın yerde satır atlama otomatik olur
print(siir)

print('--------------------------------')

bos = ("    ")
print(bos)
print(len(bos)) #len metinde kaç karakter olduğunu verir.
print(type(bos))

isim = "Ayşe Yılmaz"
print(isim)
print("Karakter sayısı:", len(isim))

print('--------------------------------')

# Tırnak içine yazılan herşey sayı bile olsa metin olur. (type string olur)

print(5 + 3)
print("5" + "3")

#  Başında 0 olan bilgiler metin olarak tutulur.

#number1= 0541 --> "SyntaxError: leading zeros in decimal integer literals are not permitted; use an 0o prefix for octal integers" hatası verir.

print('--------------------------------')

ad= "Hilal"
soyad= "Ksk"

print(ad + soyad)
print(ad + " " + soyad)

print("Merhaba " +ad+ " Hoşgeldin")

print('--------------------------------')

# yas = 18 , print("Yaşım: " + yas)  --> TypeError: can only concatenate str (not "int") to str

yas = 18
print("Yaşım:", yas)
print("Yaşım: " + str(yas))
print(f"Yaşım: {yas}")

print('--------------------------------')

print("hi "*3) # Metni *sayı kadar tekrarlar

print("=" * 30)
print(" "*8 +  "HOŞ GELDİNİZ")
print("=" * 30)

# print("Merhaba" - "ba")  -->  TypeError

print('--------------------------------')

word= "Pyhton"
print(word[0]) # Her karakterin sıra numarasını (indeks) verir.
print(word[1])
print(word[-2])

print('--------------------------------')

kelime = "Python"
print(kelime[0:3]) # Birkaç karakteri birden alır (dilimleme)
# [0:3] : 0'dan başla, 3'e kadar al (3 dahil değil).

print('--------------------------------')

#kelime = "Python" , kelime[0] = "J" --> hata verir.

kelime = "Python"
kelime = "J" + kelime[1:]
print(kelime)

print('--------------------------------')

mesaj = "merhaba dünya"

print(mesaj.upper())  #Tüm harfleri büyük yapar  #küçük i'yi tanımaz büyük I yapar
print(mesaj.title())  #Tüm harfleri büyük yapar
print("PYTHON".lower())  #Her kelimenin baş harfini büyük yapar
print("   merhaba   ".strip())  #Baştaki ve sondaki boşlukları siler

print('--------------------------------')

print("ali" == "Ali")
print("ali" == "ali")


print('--------------------------------')

##MİNİ PROGRAM 1

isim = "Ayşe Yılmaz"
bolum = "Yazılım Mühendisliği"
sehir = "Ankara"
telefon = "0532 123 45 67"

cizgi = "=" * 30

print(cizgi)
print("Ad Soyad:", isim)
print("Bölüm:   ", bolum)
print("Şehir:   ", sehir)
print("Telefon: ", telefon)
print(cizgi)

print('--------------------------------')

ad = "Ayşe"
soyad = "Yılmaz"

tam_ad = ad + " " + soyad
mesaj = "Merhaba " + tam_ad + "!"

print(tam_ad)
print(mesaj)
print("Tam adın", len(tam_ad), "karakter uzunluğunda")

print('--------------------------------')







