#include "../firmware/NeonCat/Ui.h"
#include <cassert>
#include <cstdio>
int main(){
  Pet p;
  assert(p.valid() && p.hearts()==3);
  auto advance=[&](int count){while(count--)p.minute();};
  advance(720);
  assert(p.food==42 && p.energy==42 && p.joy==54 && p.clock==0);
  advance(720);
  assert(p.food==18 && p.energy==18 && p.joy==36 && p.resting());
  advance(2880);
  assert(p.food==18 && p.joy==36 && p.energy==18 && p.clock==720 && p.lived==4320 && p.hearts()==1);
  p.care(FEED);assert(p.food==58 && !p.resting());
  p.care(SLEEP);advance(120);assert(!p.resting() && p.energy==78);
  p.care(PLAY);assert(p.energy==70);
  for(int n=0;n<200;n++)p.care(PLAY);
  assert(p.energy==5 && p.joy==100);
  for(int n=0;n<200;n++)p.care(FEED);
  assert(p.food==100 && p.valid());
  for(int m=0;m<=7;m++)for(int s=0;s<=5;s++)for(int e=0;e<3;e++)
    for(int t=0;t<3800;t+=120)Ui::render(p,Activity(s),m,e,1439,t);
  p.version=0;assert(!p.valid());
  puts("Pet and UI tests passed");
}
