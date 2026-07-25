# ==================================================
# SORU 1 (IF)
# Kullanıcıdan bir sayı alın.
# Sayı pozitifse "Pozitif", negatifse "Negatif", sıfırsa "Sıfır" yazdırın.
# ==================================================
print("--- SORU 1 ÇÖZÜMÜ ---")
sayi = float(input("Bir sayı girin: "))

if sayi > 0:
  print("Pozitif")
elif sayi < 0:
  print("Negatif")
else:
  print("Sıfır")

print("-" * 50)


# ==================================================
# SORU 2 (FOR)
# 1'den 10'a kadar (10 dahil) sayıları yazdırın.
# Ayrıca bu sayıların toplamını hesaplayıp ekrana yazdırın.
# ==================================================
print("--- SORU 2 ÇÖZÜMÜ ---")
toplam = 0

for i in range(1, 11):
  print(i)
  toplam += i

print("Toplam:", toplam)
print("-" * 50)


# ==================================================
# SORU 3 (WHILE)
# Kullanıcıdan "q" yazana kadar sürekli giriş alın.
# Kullanıcı her giriş yaptığında "Girdiniz: ..." şeklinde ekrana yazdırın.
# Kullanıcı "q" yazarsa döngü bitsin ve "Çıkış yapıldı" yazsın.
# ==================================================
print("--- SORU 3 ÇÖZÜMÜ ---")
giris = ""

while giris != "q":
  giris = input("Bir şey yazın (çıkmak için q): ")
  if giris != "q":
    print(f"Girdiniz: {giris}")

print("Çıkış yapıldı")
print("-" * 50)


# ==================================================
# SORU 4 (NESTED / İÇ İÇE YAPI)
# 1'den 20'ye kadar sayıları dolaşın.
# Eğer sayı çiftse "Çift", tekse "Tek" yazdırın.
# Ayrıca sayı 10'dan büyükse yanına "Büyük", değilse "Küçük/Eşit" yazdırın.
# Örnek çıktı: 12 -> Çift - Büyük
# ==================================================
print("--- SORU 4 ÇÖZÜMÜ ---")

for sayi in range(1, 21):
  # Çift mi tek mi kontrolü
  if sayi % 2 == 0:
    durum_tek_cift = "Çift"
  else:
    durum_tek_cift = "Tek"

  # 10'dan büyük mü kontrolü
  if sayi > 10:
    durum_boyut = "Büyük"
  else:
    durum_boyut = "Küçük/Eşit"

  print(f"{sayi} -> {durum_tek_cift} - {durum_boyut}")