import time

noktalama = ".,;:!?\"'()[]{}-“”‘’…"


# 1-) METNİN ALINMASI
secim = input("Metni dosyadan okumak için 1, elle yazmak için 2 girin: ").strip()

if secim == "2":
    metin = input("Analiz edilecek metni yazın: ")
else:
    dosya_adi = input("Dosya adını girin (varsayılan: giris.txt): ").strip()
    if dosya_adi == "":
        dosya_adi = "giris.txt"
    with open(dosya_adi, "r", encoding="utf-8") as dosya:
        metin = dosya.read()


# 2-) METİN ANALİZİ
basla_analiz = time.perf_counter()

# Cümle sayısını bul
cumle_sayisi = metin.count(".") + metin.count("!") + metin.count("?")
if cumle_sayisi == 0 and metin.strip() != "":
    cumle_sayisi = 1

# Noktalamaları temizle ve kelimeleri ayır
temiz_metin = metin.lower()
for isaret in noktalama:
    temiz_metin = temiz_metin.replace(isaret, " ")

kelimeler = temiz_metin.split()
kelime_sayisi = len(kelimeler)

# En sık kullanılan kelimeyi ve toplam harf sayısını bul
en_sik = ""
en_cok = 0
toplam_harf = 0

for k in kelimeler:
    toplam_harf = toplam_harf + len(k)
    adet = kelimeler.count(k)
    if adet > en_cok:
        en_cok = adet
        en_sik = k

ortalama = round(toplam_harf / kelime_sayisi, 2) if kelime_sayisi > 0 else 0

bitir_analiz = time.perf_counter()

print("\n--- ANALİZ SONUÇLARI ---")
print("Toplam kelime sayısı:", kelime_sayisi)
print("En sık kullanılan kelime:", en_sik, "(" + str(en_cok) + " kez)")
print("Cümle sayısı:", cumle_sayisi)
print("Ortalama kelime uzunluğu:", ortalama)


# 3-) KELİME ARAMA
aranan = input("\nAranacak kelimeyi girin: ").strip()

basla_arama = time.perf_counter()
bulunan_sayi = kelimeler.count(aranan.lower())
bitir_arama = time.perf_counter()

print("'" + aranan + "' kelimesi", bulunan_sayi, "kez bulundu.")


# 4-) KELİME DEĞİŞTİRME
degistirildi = "Hayır"
yeni_kelime = "-"
degisen_sayi = 0
basla_degistirme = 0
bitir_degistirme = 0

if bulunan_sayi > 0:
    onay = input("Bu kelimeyi değiştirmek ister misiniz? (e/h): ").strip().lower()
    if onay == "e":
        yeni_kelime = input("Yeni kelimeyi girin: ").strip()

        basla_degistirme = time.perf_counter()
        yeni_kelimeler = []
        for parca in metin.split():
            saf = parca.strip(noktalama)
            if saf.lower() == aranan.lower():
                yeni_kelimeler.append(parca.replace(saf, yeni_kelime))
                degisen_sayi = degisen_sayi + 1
            else:
                yeni_kelimeler.append(parca)

        yeni_metin = " ".join(yeni_kelimeler)
        with open("guncel_metin.txt", "w", encoding="utf-8") as dosya:
            dosya.write(yeni_metin)

        bitir_degistirme = time.perf_counter()
        degistirildi = "Evet"
        print(degisen_sayi, "kelime değiştirildi ve 'guncel_metin.txt' dosyasına kaydedildi.")


# 5-) SÜRE ÖLÇÜMÜ
analiz_suresi = bitir_analiz - basla_analiz
arama_suresi = bitir_arama - basla_arama
degistirme_suresi = bitir_degistirme - basla_degistirme

print("\n--- İŞLEM SÜRELERİ ---")
print("Analiz süresi:", analiz_suresi, "saniye")
print("Arama süresi:", arama_suresi, "saniye")
print("Değiştirme süresi:", degistirme_suresi, "saniye")


# 6-) RAPOR OLUŞTURMA
with open("operation_report.txt", "w", encoding="utf-8") as dosya:
    dosya.write("METİN ANALİZİ VE İŞLEM RAPORU\n")
    dosya.write("----------------------------------\n")
    dosya.write("Toplam Kelime Sayısı: " + str(kelime_sayisi) + "\n")
    dosya.write("En Sık Kullanılan Kelime: " + en_sik + " (" + str(en_cok) + " kez)\n")
    dosya.write("Cümle Sayısı: " + str(cumle_sayisi) + "\n")
    dosya.write("Ortalama Kelime Uzunluğu: " + str(ortalama) + "\n")
    dosya.write("Analiz Süresi: " + str(analiz_suresi) + " saniye\n")
    dosya.write("----------------------------------\n")
    dosya.write("Aranan Kelime: " + aranan + "\n")
    dosya.write("Eşleşme Sayısı: " + str(bulunan_sayi) + "\n")
    dosya.write("Arama Süresi: " + str(arama_suresi) + " saniye\n")
    dosya.write("Değiştirme Yapıldı mı?: " + degistirildi + "\n")
    dosya.write("Yeni Kelime: " + yeni_kelime + "\n")
    dosya.write("Değiştirilen Kelime Sayısı: " + str(degisen_sayi) + "\n")
    dosya.write("Değiştirme Süresi: " + str(degistirme_suresi) + " saniye\n")

print("\nTüm sonuçlar 'operation_report.txt' dosyasına kaydedildi.")