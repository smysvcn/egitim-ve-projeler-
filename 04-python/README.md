# Python Temelleri - Eğitim Projeleri

Bu depoda ABRA Yazılım Birimi Python eğitimi kapsamında yaptığım dört proje yer alıyor. Her projeyi kendi klasöründe oluşturdum ve istenen tüm adımları sade, anlaşılır bir Python yapısıyla yazdım.

## Klasörler ve Projeler

### 1. Proje 1: Kümelerle Temel İşlemler (`proje1/`)
* `girdi.json` dosyasından iki kümeyi okuyup birleşim, kesişim, fark, simetrik fark, alt küme ve ayrık küme işlemlerini yapıyor.
* Her işlemin süresini ölçüp tüm sonuçları `sonuc.json` dosyasına kaydediyor.
* **Çalıştırmak için:**
  ```bash
 cd proje1
 python kume_islemleri.py
  
3. Proje 3: Metin Analizi, Kelime Arama ve Değiştirme (proje3/)
Metni kullanıcıdan veya giris.txt dosyasından alıp toplam kelime sayısını, en sık kullanılan kelimeyi, cümle sayısını ve ortalama kelime uzunluğunu hesaplıyor.

Metin içinde kelime arama ve isteğe bağlı kelime değiştirme yapıyor.

Değişen metni guncel_metin.txt dosyasına, analiz sonuçlarını ve işlem sürelerini operation_report.txt dosyasına yazıyor.

Çalıştırmak için:
cd proje3
python metin_analizi.py

 4. Proje 4: Atbash Metin Şifreleme ve Çözme (proje4/)
29 harfli Türk alfabesine göre metin dosyalarını şifreleyip tekrar çözen bir program yazdım.

Büyük-küçük harfleri, boşlukları ve noktalama işaretlerini bozmadan giris.txt dosyasını şifreleyip sifreli.txt oluşturuyor, çözerken de cozulen.txt dosyasını kaydediyor.

İşlem sürelerini rapor.txt dosyasına yazıyor ve doğrulama seçeneğiyle metnin birebir aynı kalıp kalmadığını kontrol ediyor.

Çalıştırmak için:
cd proje4
python atbash_sifreleme.py
