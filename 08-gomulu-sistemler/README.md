# STM32 ile Servo Motor Açı Kontrolü ve UART Analizi

STM32 NUCLEO-C031C6 kartı, potansiyometre, servo motor ve I²C LCD ile Wokwi üzerinde hazırlanmış gömülü sistem projesi.

**Simülasyon:** https://wokwi.com/projects/483959577829322753

## Çalışma mantığı
- Potansiyometre A0 girişine bağlıdır. ADC ile 0-4095 aralığında okunur ve `map()` ile 0-180° açıya çevrilir.
- Açı, D9 pinindeki PWM çıkışıyla servo motora gönderilir.
- Aynı açı değeri I²C LCD'de (adres 0x27, SDA: D2, SCL: D8) derece cinsinden gösterilir.
- Program başlarken UART üzerinden (9600 baud, 8N1) "Program basladi" mesajı bir kez gönderilir.
- UART TX hattı (PA2), Logic Analyzer'ın D0 kanalına bağlıdır.

## Bağlantılar
| Bileşen | Pin |
|---|---|
| Potansiyometre SIG | A0 |
| Servo PWM | D9 |
| LCD SDA / SCL | D2 / D8 |
| Logic Analyzer D0 | PA2 (UART TX) |

## Dosyalar
- `sketch.ino`: kaynak kod
- `diagram.json`: devre bağlantıları
- `wokwi-logic (19).vcd`: Logic Analyzer kaydı
- `wokwi_gomulu.png`: devre şeması ve LCD çıktısı
- `uart_gomulu.png`: UART çözümleme görüntüsü

## UART doğrulaması
VCD kaydı çevrim içi Logic Analyzer'da açılmış, UART çözücüsü (D0, 9600, 8N1) ile "Program basladi" mesajı doğrulanmıştır. Çözülen baytlar `50 72 6F 67 72 61 6D 20 62 61 73 6C 61 64 69 0D 0A` şeklindedir.

UART çerçevesi:
- Hat boştayken lojik 1'dedir.
- Start biti 0'dır.
- 8 veri biti, en düşük bit önce olacak şekilde
