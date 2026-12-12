import time

# 1. Türk alfabesi ve ters çevrilmiş hali
kucuk_harfler = "abcçdefgğhıijklmnoöprsştuüvyz"
buyuk_harfler = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"

ters_kucuk = kucuk_harfler[::-1]
ters_buyuk = buyuk_harfler[::-1]

# 2. Eşleme tablosu (Sözlük)
tablo = {}
for i in range(29):
    tablo[kucuk_harfler[i]] = ters_kucuk[i]
    tablo[buyuk_harfler[i]] = ters_buyuk[i]


# 3. Hem şifreleme hem çözme yapan tek fonksiyon
def atbash_yap(metin):
    sonuc = ""
    for harf in metin:
        if harf in tablo:
            sonuc = sonuc + tablo[harf]
        else:
            sonuc = sonuc + harf
    return sonuc


# 4. Kullanıcıdan giriş dosyasını al
secilen_dosya = input("Şifrelenecek dosya adını girin (varsayılan: giris.txt): ").strip()
if secilen_dosya == "":
    secilen_dosya = "giris.txt"

# 5. Adım adım menü
while True:
    print("\n1 - Metni Şifrele (" + secilen_dosya + " -> sifreli.txt)")
    print("2 - Şifreli Metni Çöz (sifreli.txt -> cozulen.txt)")
    print("3 - Doğrulama Yap")
    print("4 - Çıkış")

    secim = input("Seçiminiz: ").strip()

    # ŞİFRELEME
    if secim == "1":
        try:
            with open(secilen_dosya, "r", encoding="utf-8") as f:
                metin = f.read()

            basla = time.perf_counter()
            sifreli = atbash_yap(metin)
            sure = time.perf_counter() - basla

            with open("sifreli.txt", "w", encoding="utf-8") as f:
                f.write(sifreli)

            with open("rapor.txt", "a", encoding="utf-8") as f:
                f.write("İşlem: Şifreleme | Giriş: " + secilen_dosya + " | Çıkış: sifreli.txt | Süre: " + str(sure) + " sn\n")

            print("Şifreleme tamamlandı! Süre:", sure, "saniye")

        except FileNotFoundError:
            print("Hata: Dosya bulunamadı!")

    # ŞİFRE ÇÖZME
    elif secim == "2":
        try:
            with open("sifreli.txt", "r", encoding="utf-8") as f:
                sifreli = f.read()

            basla = time.perf_counter()
            cozulen = atbash_yap(sifreli)
            sure = time.perf_counter() - basla

            with open("cozulen.txt", "w", encoding="utf-8") as f:
                f.write(cozulen)

            with open("rapor.txt", "a", encoding="utf-8") as f:
                f.write("İşlem: Çözme | Giriş: sifreli.txt | Çıkış: cozulen.txt | Süre: " + str(sure) + " sn\n")

            print("Şifre çözme tamamlandı! Süre:", sure, "saniye")

        except FileNotFoundError:
            print("Hata: Önce 1'e basıp şifreleme yapın!")

    # DOĞRULAMA
    elif secim == "3":
        try:
            with open(secilen_dosya, "r", encoding="utf-8") as f1:
                ilk_metin = f1.read()
            with open("cozulen.txt", "r", encoding="utf-8") as f2:
                son_metin = f2.read()

            if ilk_metin == son_metin:
                print("BAŞARILI: Çözülen metin başlangıç metniyle birebir aynı!")
            else:
                print("FARKLI: Metinler eşleşmedi.")

        except FileNotFoundError:
            print("Hata: Önce 1 ve 2 işlemlerini tamamlayın!")

    # ÇIKIŞ
    elif secim == "4":
        print("Çıkış yapıldı.")
        break

    else:
        print("Lütfen 1, 2, 3 veya 4 girin.")