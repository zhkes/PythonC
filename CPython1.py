print("hello")
print("------------------------------")
print(3+5) #notes for me
print("3+4")
print("------------------------------")
#Python büyük ve küçük harfi ayırır
#En kritik kural: Hata mesajını en alttan yukarıya doğru oku.
# En alttaki satır hatanın ne olduğunu söyler.

print(3**4) #üs alır
print(36//5) #bölümün tam kısmı
print(13%5) #bölümden kalan

print("------------------------------")

isim="ayse"
print(isim)

yas=18
print(yas)
print("sen",yas,"yaşındasın.")

a=54
b=10
print(a/b)

print("------------------------------")

a=26
b=3

toplam=a*b-5
print(toplam)

print("------------------------------")

puan = 10
puan = puan + 5
print(puan)

print("------------------------------")

skor = 0
print(skor)

skor = skor + 10
print(skor)

skor = skor + 10
print(skor)

print("------------------------------")

a = 5
b = a
print(a)
print(b)

print("------------------------------")

a=5
b=a
a=99     #python yukarıdan aşağıyadır
print(a)
print(b)

print("------------------------------")

ogrenci_adı2368="hilal"  #değişken adında sadece harf,vsayı ve _ kullanılabilir. Rakamla Başlayamaz.
print(ogrenci_adı2368)   #pyhton 3 türkçe karakterleri kabul eder ama yine de kullanma
                         #ogreciAdi: önerilmed. java, jsde kulllanılır
isim = "Ayşe"
Isim = "Mehmet"
ISIM = "Ali"

print(isim)
print(Isim)
print(ISIM)

print("------------------------------")

isim = "Ayşe"
Isim = "Mehmet"
ISIM = "Ali"

print(isim)
print(Isim)
print(ISIM)

print("------------------------------")

PI_SAYISI = 3.14159  #Programın başında belirlenen ve hiç değişmeyen değerler constant denir, büyük harflerle yazılır.Bu bir gelenektir. Python bunu zorlamaz.Ama büyük harf yazman diğer programcılara "bu değeri değiştirme" der.

print(type(5))
print(type(3.14))
print(type(3+4j))
print(type("hilal"))

print("------------------------------")

yas = 18
boy = 1.65
sicaklik = -5
sifir = 0
print(type(yas))
print(type(boy))
print(type(sicaklik))
print(type(sifir))

print("------------------------------")

maas=3_000_000 # Python'da rakam gruplarını alt çizgiyle ayırabilirsin:
print(maas)

print("------------------------------")

print(0b1010)   # ikilik (binary) sistem
print(0o12)     # sekizlik (octal) sistem
print(0xFF)     # onaltılık (hexadecimal) sistem

print("------------------------------")

boy = 1,65
print(boy)
print(type(boy)) # Python bunu "iki ayrı sayı" olarak yorumladı(buna tuple denir). Ondalıklı sayılar için "." kullanılır.

boy = 1.65
print(boy)
print(type(boy))

print(1,5)      # İki ayrı şey yazdırır: 1 ve 5
print(1.5)      # Bir ondalık sayı yazdırır

print("------------------------------")

print(type(5))
print(type(5.0))

print("------------------------------")

# çok büyük ya da çok küçük sayıları e harfiyle yazabilirsin. e, "10'un kuvveti" demektir:
print(1e3)       # 1 çarpı 10 üzeri 3 → 1000
print(2.5e6)     # 2.5 çarpı 10 üzeri 6 → 2500000
print(1e-3)      # 1 çarpı 10 üzeri -3 → 0.001
print(4.5e-5)    # 0.000045

# Bu yazım float üretir (1e3 bir int değil, float olur: 1000.0).
# Python da çok büyük ya da çok küçük sayıları ekrana kendisi böyle yazabilir:

print(10000000000000000.0)
print(0.00001)

print("------------------------------")

#round() sayıları yuvarlar
print(round(0.1 + 0.2, 2))
print(round(3.14159, 2))
print(round(2.71828, 3))
print(round(7.8))

print("------------------------------")

# Bölme (/) her zaman float verir, sayılar tam bölünse bile:
print(10 / 2)
print(type(10 / 2))

print("------------------------------")

# sayılar için bazı hazır fonksiyonlar
print(abs(-7))  # mutlak değer
print(max(3, 9, 5))
print(min(3, 9, 5))
print(pow(2, 5))
print(round(3.14159, 3)) # küsürattaki 3 basamağı yazar

print("------------------------------")

print(int(3.9))      # ondalığı atar
print(float(5))      # tam sayıyı ondalığa çevirir
print(int(-3.9))

print("------------------------------")

#Python'da karmaşık sayıarda i yerine j yazılır:

sayi = 3 + 4j
print(sayi)
print(type(sayi))

print("------------------------------")

# Gerçek ve sanal kısımlara şöyle ulaşılır:

sayi = 3 + 4j
print(sayi.real)
print(sayi.imag)

a = 2 + 3j
b = 1 + 1j

print(a + b)
print(a * b)
print(abs(3 + 4j)) # abs(3 + 4j) karmaşık sayının büyüklüğüdür (√(3² + 4²) = 5).

print("------------------------------")

print("MİNİ PROJE-1")

PI=3.14159
yaricap=5

alan=PI * yaricap ** 2
cevre= 2 * PI * yaricap

print("Yarıçap:", yaricap)
print("Alan:", alan)
print("Çevre:", cevre)
print("Alan (yuvarlanmış):", round(alan))
print("Çevre (yuvarlanmış", round(cevre))

print("------------------------------")

print("MİNİ PROJE-2")

not1= 85
not2= 93
not3= 52

toplam=not1+not2+not3
ortalama=toplam/3

print("Toplam:", toplam)
print("Ortalama:", ortalama)
print("Ortalama (yuvarlanmış):", round(ortalama, 1))








