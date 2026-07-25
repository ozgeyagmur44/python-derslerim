import matplotlib.pyplot as plt

# ÖRNEK VERİ SETİ
aylar = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran"]
satislar = [120, 150, 170, 160, 200, 220]
karlar = [20, 35, 40, 30, 50, 60]
reklam = [5, 8, 10, 7, 12, 15]

# SORU 1
print("SORU 1")
plt.plot(aylar, satislar)
plt.title("Aylara Göre Satışlar")
plt.xlabel("Aylar")
plt.ylabel("Satışlar")
plt.show()

# SORU 2
print("SORU 2")
plt.plot(aylar, karlar, color="red")
plt.title("Aylara Göre Kar")
plt.xlabel("Aylar")
plt.ylabel("Kar")
plt.show()

# SORU 3
print("SORU 3")
plt.plot(aylar, satislar, marker="o")
plt.title("Aylara Göre Satışlar")
plt.xlabel("Aylar")
plt.ylabel("Satışlar")
plt.show()

# SORU 4
print("SORU 4")
plt.bar(aylar, satislar)
plt.title("Aylara Göre Satışlar")
plt.xlabel("Aylar")
plt.ylabel("Satışlar")
plt.show()

# SORU 5
print("SORU 5")
plt.bar(aylar, reklam, color="green")
plt.title("Aylara Göre Reklam Harcaması")
plt.xlabel("Aylar")
plt.ylabel("Reklam")
plt.show()

# SORU 6
print("SORU 6")
plt.pie(satislar, labels=aylar, autopct="%1.1f%%")
plt.title("Satışların Aylara Göre Dağılımı")
plt.axis("equal")
plt.show()

# SORU 7
print("SORU 7")
plt.scatter(reklam, satislar)
plt.title("Reklam ve Satış İlişkisi")
plt.xlabel("Reklam Harcaması")
plt.ylabel("Satışlar")
plt.show()

# SORU 8
print("SORU 8")
plt.scatter(reklam, karlar, color="red", s=100)
plt.title("Reklam ve Kar İlişkisi")
plt.xlabel("Reklam Harcaması")
plt.ylabel("Kar")
plt.show()

# SORU 9
print("SORU 9")
plt.subplot(1, 2, 1)
plt.plot(aylar, satislar, marker="o")
plt.title("Satışlar")

plt.subplot(1, 2, 2)
plt.bar(aylar, karlar, color="orange")
plt.title("Karlar")

plt.show()

# SORU 10
print("SORU 10")
plt.figure(figsize=(10, 8))

plt.subplot(2, 2, 1)
plt.plot(aylar, satislar)
plt.title("1. Grafik: Satışlar")

plt.subplot(2, 2, 2)
plt.bar(aylar, karlar)
plt.title("2. Grafik: Karlar")

plt.subplot(2, 2, 3)
plt.scatter(reklam, satislar)
plt.title("3. Grafik: Reklam-Satış")

plt.subplot(2, 2, 4)
plt.pie(satislar, labels=aylar)
plt.title("4. Grafik: Satışlar Pasta")

plt.show()