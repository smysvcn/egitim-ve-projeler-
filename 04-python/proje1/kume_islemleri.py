import json
import time

# 1. Kullanıcıdan dosya adını al ve JSON dosyasını oku
dosya_adi = input("JSON dosya adını girin (örn: girdi.json): ")

try:
    with open(dosya_adi, "r", encoding="utf-8") as dosya:
        veri = json.load(dosya)
except FileNotFoundError:
    print("Hata: Böyle bir dosya bulunamadı!")
    exit()

# 2. Listeleri al ve küme (set) veri yapısına çevir
liste1 = veri["liste_1"]
liste2 = veri["liste_2"]

kume1 = set(liste1)
kume2 = set(liste2)

print("1. Küme:", kume1)
print("2. Küme:", kume2)

# 3. Küme işlemlerini yap ve her birinin süresini ayrı ayrı ölç
basla = time.perf_counter()
birlesim = kume1 | kume2          # Birleşim işlemi
bitir = time.perf_counter()
birlesim_sure = bitir - basla

basla = time.perf_counter()
kesisim = kume1 & kume2           # Kesişim işlemi
bitir = time.perf_counter()
kesisim_sure = bitir - basla

basla = time.perf_counter()
fark1 = kume1 - kume2             # 1. kümenin 2. kümeden farkı
bitir = time.perf_counter()
fark1_sure = bitir - basla

basla = time.perf_counter()
fark2 = kume2 - kume1             # 2. kümenin 1. kümeden farkı
bitir = time.perf_counter()
fark2_sure = bitir - basla

# 4. Sonuçları ve süreleri sözlük (dict) içinde topla
# Not: JSON dosyaları küme (set) desteklemediği için listeye çeviriyoruz.
sonuc_verisi = {
    "birlesim": sorted(list(birlesim)),
    "birlesim_suresi_saniye": birlesim_sure,
    "kesisim": sorted(list(kesisim)),
    "kesisim_suresi_saniye": kesisim_sure,
    "fark_1_2": sorted(list(fark1)),
    "fark_1_2_suresi_saniye": fark1_sure,
    "fark_2_1": sorted(list(fark2)),
    "fark_2_1_suresi_saniye": fark2_sure
}

# 5. Yeni bir JSON dosyasına kaydet
with open("sonuc.json", "w", encoding="utf-8") as cikti:
    json.dump(sonuc_verisi, cikti, indent=4, ensure_ascii=False)

print("İşlemler tamamlandı, sonuçlar 'sonuc.json' dosyasına kaydedildi.")