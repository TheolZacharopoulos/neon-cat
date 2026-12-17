#pragma once
#include <stdint.h>

enum Activity : uint8_t { HOME, PET, FEED, PLAY, SLEEP, STATS, CLOCK_SET, SOUND };
struct Pet {
  uint32_t version = 0x4e430002;
  uint32_t lived = 0;                 // powered minutes
  uint16_t clock = 720, away = 0, nap = 0;
  int16_t food = 90, joy = 90, energy = 90;
  uint8_t sound = 1;

  bool resting() const { return nap || away >= 1440; }
  static int16_t bound(int x) { return x < 5 ? 5 : (x > 100 ? 100 : x); }
  bool valid() const {
    return version == Pet{}.version && clock < 1440 && away <= 1440 && nap <= 120 &&
      food == bound(food) && joy == bound(joy) && energy == bound(energy) && sound <= 1;
  }
  void minute() {
    clock = (clock+1)%1440;
    ++lived;
    if (away >= 1440) return;         // protective rest, needs frozen
    ++away;
    bool asleep = nap > 0;
    if (nap) --nap;
    if (away > 720 && (away & 1)) return;
    unsigned ticks = away <= 720 ? away : 720+(away-720)/2;
    if (ticks % 15 == 0) food = bound(food-1);
    if (ticks % 20 == 0) joy = bound(joy-1);
    if (asleep && !(ticks % 2)) energy = bound(energy+1);
    if (!asleep && !(ticks % 15)) energy = bound(energy-1);
  }
  void care(Activity a) {
    away = 0;
    nap = a == SLEEP ? 120 : 0;
    if (a == FEED) food = bound(food+40);
    if (a == PET) joy = bound(joy+12);
    if (a == PLAY) { joy=bound(joy+30); energy=bound(energy-8); }
  }
  int hearts() const { return 1 + (food+joy+energy >= 110) + (food+joy+energy >= 210); }
};
