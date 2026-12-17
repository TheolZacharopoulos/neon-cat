#pragma once
#include <Arduino.h>
#include <SPI.h>

// Waveshare 1.3inch LCD Module, 240 x 240 ST7789. Pin row toward keys.
namespace Panel {
constexpr int CS=D3, DC=D4, RST=D5, BL=D7;
constexpr unsigned SPI_HZ=20000000;
constexpr uint8_t ROTATION=0;  // 0..3 quarter turns
constexpr bool BGR=false;
constexpr bool INVERT=true;
static_assert(ROTATION<4);
constexpr uint8_t MAD[]={0x00,0x60,0xc0,0xa0};
constexpr uint16_t X0[]={0,80,0,0}, Y0[]={0,0,80,0};
inline void select(){
  SPI.beginTransaction(SPISettings(SPI_HZ,MSBFIRST,SPI_MODE0));
  digitalWrite(CS,LOW);
}
inline void finish(){ digitalWrite(CS,HIGH); SPI.endTransaction(); }
inline void command(uint8_t op){
  digitalWrite(DC,LOW); SPI.transfer(op); digitalWrite(DC,HIGH);
}
inline void send(uint8_t op,int arg=-1){
  select(); command(op); if(arg>=0) SPI.transfer(uint8_t(arg)); finish();
}
inline void init(){
  for (int pin : {CS,DC,RST,BL}) pinMode(pin,OUTPUT);
  digitalWrite(BL,LOW); digitalWrite(CS,HIGH);
  SPI.begin(D8,-1,D10,-1);  // leave D9 available for the right button
  digitalWrite(RST,HIGH); delay(10); digitalWrite(RST,LOW); delay(20);
  digitalWrite(RST,HIGH); delay(150);
  send(0x01); delay(150); send(0x11); delay(150);
  send(0x3a,0x55); send(0x36,MAD[ROTATION] | (BGR ? 8 : 0));
  send(INVERT ? 0x21 : 0x20); send(0x13); delay(10); send(0x29); delay(30);
}
inline void window(uint8_t op,uint16_t start){
  command(op); SPI.transfer(start>>8); SPI.transfer(start&255);
  SPI.transfer((start+239)>>8); SPI.transfer((start+239)&255);
}
inline void show(const uint16_t *pixels){
  static uint8_t row[480];
  select(); window(0x2a,X0[ROTATION]); window(0x2b,Y0[ROTATION]); command(0x2c);
  for(int y=0;y<80;++y){
    int i=0;
    for(int x=0;x<80;++x){
      uint16_t c=*pixels++;
      for(int n=0;n<3;++n){row[i++]=c>>8;row[i++]=c&255;}
    }
    for(int n=0;n<3;++n) SPI.writeBytes(row,sizeof row);
  }
  finish(); digitalWrite(BL,HIGH);
}
inline void sleep(){ digitalWrite(BL,LOW);send(0x28);send(0x10);delay(130); }
}
