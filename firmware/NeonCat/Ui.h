#pragma once
#include "Pet.h"
#include "Art.h"
#include <stdio.h>
#include <string.h>
namespace Ui {
static uint16_t buf[6400];
constexpr uint16_t dark=0x2186, lime=0x87e2, amber=0xfd62, cream=0xffdb;
inline void box(int x,int y,int w,int h,uint16_t c) {
  for(int j=y;j<y+h;++j) for(int i=x;i<x+w;++i) buf[j*80+i]=c;
}
// 3 x 5 glyphs, rows packed high to low
inline void text(int x,int y,const char* s,uint16_t c=cream,int scale=1){
  static const char keys[]="0123456789:ABCDEFGHIJKLMNOPQRSTUVWXYZ-";
  static const uint16_t glyph[]={
    075557,026227,071747,071717,055711,074717,074757,071111,075757,075717,002020,
    025755,065656,034443,065556,074647,074644,034553,055755,072227,011152,055655,
    044447,057755,057775,025552,075744,025573,075765,074217,072222,055557,055552,
    055775,055255,055222,071247,000700};
  static_assert(sizeof glyph/sizeof glyph[0]==sizeof keys-1);
  while(*s){
    const char* p=strchr(keys,*s++);
    if(p)for(int j=0;j<15;++j) if(glyph[p-keys] & (1<<(14-j)))
      box(x+j%3*scale,y+j/3*scale,scale,scale,c);
    x+=4*scale;
  }
}
inline void clockText(int x,int y,int time,int scale){
  char out[16]; snprintf(out,sizeof out,"%02d:%02d",time/60,time%60);text(x,y,out,cream,scale);
}
inline void render(const Pet& pet,Activity mode,int menu,int edit,int value,uint32_t now){
  if(edit){
    box(0,0,80,80,dark); text(20,12,"SET CLOCK",lime);
    clockText(20,29,value,2); box(edit==1?20:44,42,14,2,amber);
    text(5,56,"A ADD  B NEXT");text(5,66,"C CANCEL"); return;
  }
  if(mode==STATS){
    box(0,0,80,80,dark);text(5,5,"STATUS",lime);clockText(56,5,pet.clock,1);
    int val[]={pet.food,pet.joy,pet.energy};
    const char *names[]={"FOOD","JOY","REST"};
    for(int i=0;i<3;i++){int y=18+i*13;text(5,y,names[i]);box(25,y,50,5,0x4aab);box(25,y,val[i]/2,5,i==1?amber:lime);}
    char days[20]; snprintf(days,sizeof days,"DAY %lu",(unsigned long)(1+pet.lived/1440));
    text(5,59,days);text(5,70,"C BACK",amber);return;
  }
  Activity scene=pet.resting()?SLEEP:mode;
  if(scene> SLEEP)scene=HOME;
  int frame=scene==PLAY?(now/170)%3:(now%3800<160?2:(now/700)%2);
  memcpy(buf,frames[scene*3+frame],sizeof buf);
  box(0,0,80,13,dark);
  for(int i=0;i<3;i++){
    uint16_t c=i<pet.hearts()?amber:0x528a; int x=4+10*i;
    box(x+1,3,2,1,c); box(x+4,3,2,1,c); box(x,4,7,2,c);
    for(int j=1;j<=3;j++) box(x+j,5+j,7-j*2,1,c);
  }
  clockText(56,4,pet.clock,1);
  if(menu){
    const char *label[]={"","PET","FEED","PLAY","SLEEP","STATS","CLOCK",pet.sound?"MUTE":"UNMUTE"};
    box(0,69,80,11,dark);text(40-int(strlen(label[menu]))*2,72,label[menu],lime);
  }else if(pet.away==1440){
    box(0,69,80,11,dark);text(13,72,"B TO FEED",lime);
  }
}
}
