**Simülasyon:** https://wokwi.com/projects/483959577829322753
# STM32 ile Servo Motor Açı Kontrolü ve UART Analizi

NUCLEO-C031C6 kartı, potansiyometre, servo motor ve I²C LCD ile Wokwi üzerinde hazırlanmış gömülü sistem projesi.

**Simülasyon:** https://wokwi.com/projects/483959577829322753

## Çalışma mantığı
- Potansiyometre A0 girişine bağlıdır. ADC ile 0-4095 okunur ve `map()` ile 0-180° açıya çevrilir.
- Açı, D9 pinindeki PWM çıkışıyla servo motora gönderilir.
- Açı değeri I²C LCD'de (adres 0x27, SDA: D2, SCL: D8) derece cinsinden gösterilir.
- Program başlarken UART üzerinden (9600 baud, 8N1) "Program basladi" mesajı bir kez gönderilir.
- UART TX hattı (PA2), Logic Analyzer'ın D0 kanalına bağlıdır.

## Dosyalar
- `sketch.ino`: kaynak kod
- `diagram.json`: devre bağlantıları
- `wokwi-logic.vcd`: Logic Analyzer kaydı
- `wokwi_gömülü.png`: devre şeması
- `uart.png`: UART çözümleme görüntüsü

## UART doğrulaması
VCD kaydı çevrim içi Logic Analyzer'da açılmış, UART çözücüsü (D0, 9600, 8N1) ile "Program basladi" mesajı doğrulanmıştır. Hat boştayken 1'dir, start biti 0'dır, 8 veri biti en düşük bit önce gönderilir, stop biti 1'dir.

![Devre şeması](wokwi_gömülü.png)
![UART çözümleme](uart.png)
