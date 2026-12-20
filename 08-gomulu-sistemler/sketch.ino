#include <Wire.h>
#include "LiquidCrystal_I2C.h"
#include <Servo.h>

#define I2C_ADDR    0x27
#define LCD_COLUMNS 20
#define LCD_LINES   4

const int potPin   = A0;
const int servoPin = D9;

LiquidCrystal_I2C lcd(I2C_ADDR, LCD_COLUMNS, LCD_LINES);
Servo servo;
int sonAci = -1;

void setup() {
  Serial.begin(9600);
  Serial.println("Program basladi");   // PA2 (TX) -> Logic Analyzer D0

  analogReadResolution(12);            // 0-4095

  Wire.begin();
  lcd.init();
  lcd.backlight();
  lcd.setCursor(0, 0);
  lcd.print("Servo Kontrol");

  servo.attach(servoPin);
}

void loop() {
  long toplam = 0;
  for (int i = 0; i < 8; i++) {
    toplam += analogRead(potPin);
  }
  int adc = toplam / 8;

  int aci = map(adc, 0, 4095, 0, 180);
  aci = constrain(aci, 0, 180);

  if (aci != sonAci) {
    servo.write(aci);

    lcd.setCursor(0, 1);
    lcd.print("Aci: ");
    lcd.print(aci);
    lcd.print((char)223);              // derece işareti (°)
    lcd.print("   ");

    sonAci = aci;
  }
  delay(20);
}
