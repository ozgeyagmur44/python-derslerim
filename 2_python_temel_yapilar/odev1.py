# ==========================================================
# SORU 1
# Bir değişken tanımlayalım: ad = "Kaan", yas = 25, ortalama = 3.45
# Bu değişkenlerin tiplerini type() ile yazdıralım.
# ==========================================================

ad = "Kaan"
yas = 25
ortalama = 3.45

print("SORU 1 ÇÖZÜM:")
print(ad, type(ad))
print(yas, type(yas))
print(ortalama, type(ortalama))
print("-" * 50)


# ==========================================================
# SORU 2
# Kullanıcıdan yaş bilgisini input() ile alalım.
# Bu yaşın tipini ekrana basalım ve 5 yıl ekleyip sonucu yazdıralım.
# Not: input() her zaman string döndürür, int'e çevirmeyi unutmayalım.
# ==========================================================

print("SORU 2 ÇÖZÜM:")
yas_str = input("Yaşınızı girin: ")
print("Gelen veri tipi:", type(yas_str))

yas_int = int(yas_str)
print("5 yıl sonra yas:", yas_int + 5)
print("-" * 50)


# ==========================================================
# SORU 3
# Bir ürün fiyatı (float) alalım, %18 KDV hesaplayalım.
# Toplam fiyatı 2 basamak olacak şekilde yazdıralım.
# ==========================================================

print("SORU 3 ÇÖZÜM:")
urun_fiyati = float(input("Ürün fiyatını girin: "))
kdv_tutari = urun_fiyati * 0.18
toplam_fiyat = urun_fiyati + kdv_tutari
print(f"Toplam fiyat (2 basamaklı): {toplam_fiyat:.2f}")
print("-" * 50)


# ==========================================================
# SORU 4
# Bir liste oluşturalım: sayilar = [10, 20, 30, 40, 50]
# - İlk elemanı yazdıralım
# - Son elemanı yazdıralım
# - 2. indexten sona kadar olan parçayı yazdıralım
# - Listeye 60 ekleyelim
# - Listedeki 20 değerini silelim
# ==========================================================

print("SORU 4 ÇÖZÜM:")
sayilar = [10, 20, 30, 40, 50]
print("İlk eleman:", sayilar[0])
print("Son eleman:", sayilar[-1])
print("2. indexten sonrasına kadar:", sayilar[2:])

sayilar.append(60)
print("60 eklendi:", sayilar)

sayilar.remove(20)
print("20 silindi:", sayilar)
print("-" * 50)


# ==========================================================
# SORU 5
# Bir tuple oluşturalım: koordinat = (12, 34)
# - x ve y'yi yazdıralım
# - Tuple'ın değiştirilemediğini göstermek için (yorum satırıyla) örnek verelim
# ==========================================================

print("SORU 5 ÇÖZÜM:")
koordinat = (12, 34)
x, y = koordinat
print("x:", x)
print("y:", y)

# koordinat[0] = 90  # Bu satır hata verir çünkü tuple immutable (değiştirilemez)
print("-" * 50)


# ==========================================================
# SORU 6
# Bir sözlük (dictionary) oluşturalım:
# ogrenci = {"isim": "Ayşe", "yas": 22, "bolum": "Yazılım"}
# - Öğrencinin ismini yazdıralım
# - "not" anahtarı ile 90 ekleyelim
# - "yas" değerini 23 yaparak güncelleyelim
# - Tüm anahtarları ve tüm değerleri yazdıralım
# ==========================================================

print("SORU 6 ÇÖZÜM:")
ogrenci = {"isim": "Ayşe", "yas": 22, "bolum": "Yazılım"}
print("Öğrenci ismi:", ogrenci["isim"])

ogrenci["not"] = 90
ogrenci["yas"] = 23

print("Güncel sözlük:", ogrenci)
print("Anahtarlar:", list(ogrenci.keys()))
print("Değerler:", list(ogrenci.values()))
print("-" * 50)


# ==========================================================
# SORU 7
# Set oluşturalım ve tekrar edenleri temizleyelim:
# liste = ["Ali", "Ayşe", "Ali", "Mehmet", "Ayşe"]
# - Listeyi set'e çevirip benzersiz isimleri yazdıralım
# - Benzersiz isim sayısını yazdıralım
# ==========================================================

print("SORU 7 ÇÖZÜM:")
liste = ["Ali", "Ayşe", "Ali", "Mehmet", "Ayşe"]
benzersiz_isimler = set(liste)
print("Benzersiz isimler:", benzersiz_isimler)
print("Benzersiz isim sayısı:", len(benzersiz_isimler))
print("-" * 50)
