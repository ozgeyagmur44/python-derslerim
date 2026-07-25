import numpy as np

# ==================================================
# SORU 1
# 1) NumPy kullanarak 1'den 20'ye kadar sayılardan oluşan bir dizi oluşturun.
# 2) Dizinin kaç eleman içerdiğini ekrana yazdırın.
# ==================================================
print("--- SORU 1 ---")
dizi1 = np.arange(1, 21)
print("Dizi:", dizi1)
print("Eleman sayısı:", dizi1.size)
print("-" * 40)


# ==================================================
# SORU 2
# 1) [5, 10, 15, 20, 25] değerlerinden oluşan bir NumPy dizisi oluşturun.
# 2) Dizideki tüm elemanları 3 ile çarpın.
# 3) Sonucu ekrana yazdırın.
# ==================================================
print("--- SORU 2 ---")
dizi2 = np.array([5, 10, 15, 20, 25])
sonuc2 = dizi2 * 3
print("Sonuç:", sonuc2)
print("-" * 40)


# ==================================================
# SORU 3
# 1) 0'dan 30'a kadar sayılar içeren bir dizi oluşturun.
# 2) Bu diziden sadece 10 ile 20 arasındaki elemanları slicing kullanarak seçin.
# ==================================================
print("--- SORU 3 ---")
dizi3 = np.arange(0, 31)
secim = dizi3[10:21]
print("Seçilen elemanlar:", secim)
print("-" * 40)


# ==================================================
# SORU 4
# 1) [1,2,3] ve [4,5,6] dizilerini oluşturun.
# 2) Bu iki diziyi NumPy kullanarak birleştirin.
# ==================================================
print("--- SORU 4 ---")
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
birlesmis = np.concatenate((a, b))
print("Birleşmiş dizi:", birlesmis)
print("-" * 40)


# ==================================================
# SORU 5
# 1) 1'den 12'ye kadar sayılar içeren bir dizi oluşturun.
# 2) Bu diziyi reshape kullanarak 3x4 boyutunda bir matrise dönüştürün.
# 3) Matrisin shape değerini yazdırın.
# ==================================================
print("--- SORU 5 ---")
dizi5 = np.arange(1, 13)
matris5 = dizi5.reshape(3, 4)
print("Matris:\n", matris5)
print("Shape:", matris5.shape)
print("-" * 40)


# ==================================================
# SORU 6
# 1) Aşağıdaki matrisi oluşturun:
#    [[1,2,3],
#     [4,5,6],
#     [7,8,9]]
# 2) İkinci satırı ekrana yazdırın.
# 3) İkinci sütunu ekrana yazdırın.
# ==================================================
print("--- SORU 6 ---")
matris6 = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("İkinci satır:", matris6[1])
print("İkinci sütun:", matris6[:, 1])
print("-" * 40)


# ==================================================
# SORU 7
# 1) 3x3 boyutunda rastgele sayılardan oluşan bir matris oluşturun.
# 2) Matrisin ortalamasını hesaplayın.
# 3) Matrisin maksimum değerini yazdırın.
# ==================================================
print("--- SORU 7 ---")
matris7 = np.random.rand(3, 3)
print("Matris:\n", matris7)
print("Ortalama:", np.mean(matris7))
print("Max:", np.max(matris7))
print("-" * 40)


# ==================================================
# SORU 8
# 1) [2,4,6,8] ve [1,3,5,7] dizilerini oluşturun.
# 2) Dizileri eleman bazlı çarpın.
# 3) Sonucu ekrana yazdırın.
# ==================================================
print("--- SORU 8 ---")
dizi_a = np.array([2, 4, 6, 8])
dizi_b = np.array([1, 3, 5, 7])
carpim_sonuc = dizi_a * dizi_b
print("Çarpım sonucu:", carpim_sonuc)
print("-" * 40)


# ==================================================
# SORU 9
# 1) 1'den 9'a kadar sayılar içeren bir dizi oluşturun.
# 2) Bu diziyi 3x3 matrise dönüştürün.
# 3) Matrisin transpose'unu hesaplayın.
# ==================================================
print("--- SORU 9 ---")
dizi9 = np.arange(1, 10)
matris9 = dizi9.reshape(3, 3)
transpoze = matris9.T
print("Matris:\n", matris9)
print("Transpose:\n", transpoze)
print("-" * 40)


# ==================================================
# SORU 10
# 1) 1 ile 50 arasında rastgele 10 tam sayı üretin.
# 2) Bu sayılardan oluşan dizinin toplamını hesaplayın.
# 3) Dizinin ortalamasını yazdırın.
# ==================================================
print("--- SORU 10 ---")
sayilar = np.random.randint(1, 51, 10)
print("Rastgele sayılar:", sayilar)
print("Toplam:", np.sum(sayilar))
print("Ortalama:", np.mean(sayilar))