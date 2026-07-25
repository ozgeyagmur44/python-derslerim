# ÖRNEK 1: Temel Sınıf (Class) ve Nesne Oluşturma
class Ogrenci:
    def __init__(self, isim, yas, bolum):
        self.isim = isim
        self.yas = yas
        self.bolum = bolum

    def ders_calis(self):
        print(f"{self.isim} ders çalışıyor.")

# Nesne türetme
ogrenci1 = Ogrenci("Ali", 21, "Bilgisayar")
ogrenci2 = Ogrenci("Ayşe", 20, "Yazılım")

print("Öğrenci 1:", ogrenci1.isim, ogrenci1.yas, ogrenci1.bolum)
ogrenci1.ders_calis()
print("-" * 50)


# ÖRNEK 2: Kitap Sınıfı Örneği
print("SORU / UYGULAMA 2")
class Kitap:
    def __init__(self, ad, yazar, sayfa_sayisi):
        self.ad = ad
        self.yazar = yazar
        self.sayfa_sayisi = sayfa_sayisi

    etiket = "Kitap Bilgileri" # Sınıf değişkeni

# Kitap nesneleri
kitap1 = Kitap("Python Programlama", "Kaan", 500)

print(f"Kitap: {kitap1.ad}")
print(f"Yazar: {kitap1.yazar}")
print(f"Sayfa sayısı: {kitap1.sayfa_sayisi}")
print("-" * 50)


# ÖRNEK 3: OOP Mini Proje (Veri Analizi Aracı)
print("MİNİ PROJE: Veri Analizi Aracı")

class VeriAnalizi:
    def __init__(self, sayilar):
        self.sayilar = sayilar

    def toplamini_hesapla(self):
        return sum(self.sayilar)

    def ortalamasini_bul(self):
        return sum(self.sayilar) / len(self.sayilar)

    def en_buyuk_ve_kucuk(self):
        return max(self.sayilar), min(self.sayilar)

# Proje testi
veri_seti = [10, 20, 30, 40, 50]
analiz = VeriAnalizi(veri_seti)

print("Sayılar:", analiz.sayilar)
print("Toplam:", analiz.toplamini_hesapla())
print("Ortalama:", analiz.ortalamasini_bul())
en_buyuk, en_kucuk = analiz.en_buyuk_ve_kucuk()
print(f"En büyük: {en_buyuk}, En küçük: {en_kucuk}")