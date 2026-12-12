# Python Temelleri - Eğitim Projeleri

Bu depoda ABRA Yazılım Birimi Python eğitimi kapsamında yaptığım dört proje yer alıyor. Her projeyi kendi klasöründe oluşturdum ve istenen tüm adımları sade, anlaşılır bir Python yapısıyla yazdım.

## Klasörler ve Projeler

### 1. Proje 1: Kümelerle Temel İşlemler (`proje1/`)
* `girdi.json` dosyasından iki kümeyi okuyup birleşim, kesişim, fark, simetrik fark, alt küme ve ayrık küme işlemlerini yapıyor.
* Her işlemin süresini ölçüp tüm sonuçları `sonuc.json` dosyasına kaydediyor.
* Çalıştırmak için: `cd proje1` sonra `python kume_islemleri.py`

### 2. Proje 2: ZeroMQ ve PyQt5 Kütüphane Yönetim Sistemi (`proje2/`)
* ZeroMQ (REQ-REP) ve PyQt5 kullanarak istemci-sunucu mantığıyla çalışan bir kütüphane uygulaması yaptım.
* Arayüz üzerinden kitap listeleme, arama, yeni kitap ekleme, ödünç alma ve iade etme işlemleri yapılabiliyor; tüm veriler `ornek.json` dosyasında tutulup güncelleniyor.
* Gerekli kütüphaneler: `pip install pyzmq PyQt5`
* Çalıştırmak için: `cd proje2` sonra `python sunucu.py` (ayrı bir terminalde `python istemci.py`)

### 3. Proje 3: Metin Analizi, Kelime Arama ve Değiştirme (`proje3/`)
* `giris.txt` dosyasından veya kullanıcıdan metni alıp toplam kelimeyi, en sık geçen kelimeyi, cümle sayısını ve ortalama kelime uzunluğunu buluyor.
* Metinde istenen kelimeyi arayıp değiştiriyor; güncel metni `guncel_metin.txt` dosyasına, analiz ve süre sonuçlarını `operation_report.txt` dosyasına yazıyor.
* Çalıştırmak için: `cd proje3` sonra `python metin_analizi.py`

### 4. Proje 4: Atbash Metin Şifreleme ve Çözme (`proje4/`)
* 29 harfli Türk alfabesini tersten eşleştirerek metin dosyalarını şifreleyip tekrar çözüyor.
* `giris.txt` dosyasını şifreleyip `sifreli.txt` olarak, çözerken de `cozulen.txt` olarak kaydediyor; işlem sürelerini `rapor.txt` dosyasına yazıp doğrulama yapıyor.
* Çalıştırmak için: `cd proje4` sonra `python atbash_sifreleme.py`
