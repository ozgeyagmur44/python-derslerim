# ==================================================
# HATA YÖNETİMİ PROJESİ (Bozuk Veri Temizleme)
# Amaç:
# - Dosyayı oku
# - Sayıya çevrilemeyen satırları atla
# - Geçerli notları topla
# - Ortalama hesapla
# ==================================================

print("--- Hata Yönetimi Projesi Başlıyor ---")

# 1. Önce içinde hem sayıların hem de harflerin (bozuk verilerin) olduğu bir dosya oluşturalım
dosya_adi = "notlar_hatali.txt"

with open(dosya_adi, "w", encoding="utf-8") as dosya:
  dosya.write("70\n")
  dosya.write("85\n")
  dosya.write("abc\n")  # Bozuk veri
  dosya.write("90\n")
  dosya.write("50\n")
  dosya.write("hata\n")  # Bozuk veri
  dosya.write("60\n")

print(f"'{dosya_adi}' dosyası örnek verilerle oluşturuldu.")

# 2. Dosyayı okuyup try-except kullanarak hatalı satırları ayıklayalım
toplam = 0
adet = 0

try:
  with open(dosya_adi, "r", encoding="utf-8") as dosya:
    for satir in dosya:
      temiz_satir = satir.strip()
      try:
        # Metni sayıya çevirmeyi deniyoruz ('abc' veya 'hata' gelirse ValueError hatası patlar)
        sayi = int(temiz_satir)
        toplam += sayi
        adet += 1
        print(f"Başarıyla okunan sayı: {sayi}")
      except ValueError:
        # Sayıya çevrilemeyen hatalı satırları yakalayıp programın çökmesini engelliyoruz
        print(f"--> Hatalı/Bozuk veri atlandı: '{temiz_satir}'")

  # 3. Ortalamayı hesaplayalım (Sıfıra bölünme hatasını önlemek için kontrol ekliyoruz)
  if adet > 0:
    ortalama = toplam / adet
    print("\n--- Sonuçlar ---")
    print(f"Geçerli Notların Toplamı: {toplam}")
    print(f"Geçerli Not Adedi: {adet}")
    print(f"Genel Ortalama: {ortalama}")
  else:
    print("Hiç geçerli sayı bulunamadı!")

except FileNotFoundError:
  print("Hata: Dosya bulunamadı!")

print("-" * 50)