import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("--- 1. ADIM: CSV Dosyasından Öğrenci Verilerini Oku ---")
# Örnek olması için kodun içinde geçici bir CSV benzeri veri oluşturalım veya okutalım:
# Normalde: df = pd.read_csv("ogrenciler.csv")
data = {
    "isim": ["Ahmet", "Ayşe", "Mehmet", "Zeynep", "Ali", "Fatma"],
    "yas": [20, 21, 22, 20, 23, 21],
    "bolum": ["Bilgisayar", "Yazılım", "Elektrik", "Bilgisayar", "Yazılım", "Elektrik"],
    "not": [75, 90, 45, 85, 60, 30]
}
df = pd.DataFrame(data)
print(df)
print("-" * 50)


print("--- 2. ADIM: Temel İstatistiksel Hesaplamalar ---")
ortalama_not = df["not"].mean()
en_yuksek_not = df["not"].max()
en_dusuk_not = df["not"].min()

print(f"Ortalama Not: {ortalama_not}")
print(f"En Yüksek Not: {en_yuksek_not}")
print(f"En Düşük Not: {en_dusuk_not}")
print("-" * 50)


print("--- 3. ADIM: Filtreleme ---")
# Notu 50'den büyük olan başarılı öğrenciler
basarililar = df[df["not"] > 50]
print("Notu 50'den Büyük Olanlar:")
print(basarililar)
print("-" * 50)


print("--- 4. ADIM: Öğrenci Notu Görselleştirme ---")
plt.figure(figsize=(8, 5))
plt.bar(df["isim"], df["not"], color="skyblue")
plt.title("Öğrenci Notları Dağılımı")
plt.xlabel("Öğrenciler")
plt.ylabel("Notlar")
plt.show()


print("--- 5. ADIM: OOP (Sınıf) ile Yapı Üzerinde Toplama ---")
class OgrenciAnaliz:
    def __init__(self, dataframe):
        self.df = dataframe

    def sinif_ortalamasi(self):
        return self.df["not"].mean()

    def gecenler(self):
        return self.df[self.df["not"] >= 50]

# Sınıfı test edelim
analizci = OgrenciAnaliz(df)
print("Sınıf Ortalaması (OOP ile):", analizci.sinif_ortalamasi())
print("Geçenler Listesi:")
print(analizci.gecenler())
print("-" * 50)


print("--- 6. ADIM: Hata Yönetimi (Try-Except) ---")
try:
    # Olmayan bir dosyayı okumaya çalışarak hata yönetimi yapalım
    dosya_adi = "olmayan_dosya.csv"
    print(f"{dosya_adi} okunmaya çalışılıyor...")
    yeni_df = pd.read_csv(dosya_adi)
except FileNotFoundError:
    print("HATA: Belirtilen dosya bulunamadı! Lütfen dosya adını ve yolunu kontrol edin.")
except Exception as e:
    print(f"Beklenmeyen bir hata oluştu: {e}")