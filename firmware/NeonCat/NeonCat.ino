// Neon Cat B02. Arduino-ESP32 3.3.7, XIAO_ESP32C5. See docs/Build.pdf.
#include <Arduino.h>
#include <Preferences.h>
#include <esp_sleep.h>
#include "Panel.h"
#include "Ui.h"

constexpr int keys[]={D0,D1,D9};
constexpr int PIEZO=D6;
constexpr uint32_t IDLE_MS=45000;
Preferences prefs;
Pet pet;
Activity mode=HOME;
int menu=0,edit=0,editTime=0;
uint32_t lastInput,minuteStart,lastFrame,lastSave,actionStart;
bool redraw=true,storage=false,dirty=false;
uint8_t rawButtons(){
  return (!digitalRead(keys[0])) | ((!digitalRead(keys[1]))<<1) | ((!digitalRead(keys[2]))<<2);
}
void savePet(){
  if(storage && dirty && prefs.putBytes("pet",&pet,sizeof pet)==sizeof pet)dirty=false;
  lastSave=millis();
}
void chirp(){if(pet.sound)tone(PIEZO,3950,45);}
void handleKey(uint8_t key){
  lastInput=millis();redraw=true;
  if(edit){
    if(key==1)editTime=edit==1?(editTime+60)%1440:(editTime/60)*60+(editTime+1)%60;
    if(key==2 && ++edit==3){pet.clock=editTime;minuteStart=millis();edit=0;dirty=true;}
    if(key==4)edit=0;
  }else if(key==4){
    if(!menu && mode==HOME && pet.resting()){pet.care(HOME);dirty=true;}
    edit=menu=0;mode=HOME;
  }else if(key==1){
    mode=HOME;menu=menu?menu%7+1:2;
  }else if(key==2){
    Activity a=menu?Activity(menu):(pet.away==1440?FEED:PET);
    menu=0;mode=HOME;
    if(a==CLOCK_SET){editTime=pet.clock;edit=1;}
    else if(a==SOUND){pet.sound=!pet.sound;dirty=true;}
    else if(a==STATS)mode=STATS;
    else{pet.care(a);dirty=true;actionStart=millis();mode=a==SLEEP?HOME:a;}
  }
  chirp();
}
void advanceTime(){
  while(millis()-minuteStart>=60000){minuteStart+=60000;pet.minute();dirty=true;}
  if(millis()-lastSave>=1800000)savePet();
}
void standby(){
  mode=HOME;menu=edit=0;savePet();Panel::sleep();
  // Short timer wake intervals allow any button to resume on this board.
  while(!rawButtons()){
    esp_sleep_enable_timer_wakeup(125000);
    if(esp_light_sleep_start()!=ESP_OK)delay(120);
    advanceTime();
  }
  Panel::init();
  while(rawButtons()){advanceTime();delay(10);}
  lastInput=millis();redraw=true;
}
void setup(){
  for(int pin:keys)pinMode(pin,INPUT_PULLUP);
  pinMode(PIEZO,OUTPUT);digitalWrite(PIEZO,LOW);
  storage=prefs.begin("neoncat",false);
  if(storage && prefs.getBytesLength("pet")==sizeof pet){
    Pet tmp;
    if(prefs.getBytes("pet",&tmp,sizeof tmp)==sizeof tmp && tmp.valid())pet=tmp;
  }
  Panel::init();
  Ui::box(0,0,80,80,0xffff);
  for(int i=0;i<3;i++)Ui::box(1+i*26,1,26,78,i==0?0xf800:i==1?0x07e0:0x001f);
  Panel::show(Ui::buf);chirp();delay(1100);
  minuteStart=lastInput=lastSave=millis();
}
void loop(){
  static uint8_t stable=0,previous=0;
  static uint32_t change=0;
  advanceTime();
  uint8_t current=rawButtons();
  uint32_t now=millis();
  if(current!=previous){previous=current;change=now;}
  if(current!=stable && now-change>=28){
    stable=current;
    if(current==1 || current==2 || current==4)handleKey(current);
  }
  now=millis();
  if(mode>=PET && mode<=PLAY && now-actionStart>4000){mode=HOME;redraw=true;}
  if(!current && now-lastInput>=IDLE_MS){standby();return;}
  if(redraw || now-lastFrame>=140){
    Ui::render(pet,mode,menu,edit,editTime,now);Panel::show(Ui::buf);
    lastFrame=now;redraw=false;
  }
  delay(6);
}
