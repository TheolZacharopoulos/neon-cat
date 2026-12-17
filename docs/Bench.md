# Bench card · B02

Use alongside the [build manual](Build.pdf). Print a copy for recording actual measurements. Leave USB and battery unplugged whenever soldering, checking resistance or assembling. Only connect power for the stated electrical tests.

## Parts acceptance

| Check | Design target | Actual |
|---|---|---|
| Bare XIAO ESP32-C5 | 17.8 × 21 mm, no headers | ___ |
| Display PCB | 31 × 45 mm, four holes on 26 × 40 centres | ___ |
| PCB front to glass | 3.6 mm available at the posts, allow clearance | ___ |
| Lit centre below top of display board | 19 mm estimated, verify by border test | ___ |
| Rear LCD socket | Model reserves 20 × 6 × 6.5 mm. Leave empty | ___ |
| Bare switch height above bridge | 4.3 mm, 0.2 mm nominal gap to flange | ___ |
| Bare button travel and return | Three independent clicks with no sticking | ___ |
| USB opening | 14 × 8.7 mm, receptacle centre about 7.55 mm above rear exterior | ___ |
| Cell and protection board | 29 × 36 mm footprint. Maximum total height with tape 6.5 mm | ___ |
| Clearance above battery | At least 2 mm to rigid guard, nothing pressed against pouch | ___ |

The 26.4 mm bezel opening allows 1.5 mm per side around a centred active area. If the estimated offset differs, test the full border before using adhesive. Adjust the opening and bezel in CAD if needed. If the PCB cannot seat without pressure on the glass, stop and adapt the post height. Never sand a populated board or a battery.

## Net list

Follow pad names on the boards. The suggested colours are for self-made leads only. The XIAO names below describe its component side with USB-C up. The board turns half a turn in the case. Photograph and mark your leads before turning it over.

| Check | Suggested colour | XIAO | GPIO | Endpoint |
|---|---|---|---|---|
| [ ] | red | 3V3 | supply | LCD VCC |
| [ ] | black | GND | return | LCD GND, all three switch returns, piezo return |
| [ ] | blue | D8 | 8 | LCD CLK |
| [ ] | green | D10 | 10 | LCD DIN / MOSI |
| [ ] | violet | D3 | 7 | LCD CS |
| [ ] | white | D4 | 23 | LCD DC |
| [ ] | orange | D5 | 24 | LCD RST |
| [ ] | yellow | D7 | 12 | LCD BL on the Waveshare board with transistor driver |
| [ ] | tag A | D0 | 1 | Left normally open switch to GND |
| [ ] | tag B | D1 | 0 | Centre normally open switch to GND |
| [ ] | tag C | D9 | 9 | Right normally open switch to GND |
| [ ] | tag P | D6 | 11 | 330 ohm series resistor, passive piezo, GND |
| [ ] | verified + | BAT+ on underside | battery | Positive JST-PH contact, empty harness only |
| [ ] | verified - | BAT- on underside | battery | Negative JST-PH contact, empty harness only |

Leave D2 and 5V unused. There is no LCD MISO wire. Firmware enables internal pull-ups on the key inputs. Do not substitute a magnetic speaker or connect a raw backlight LED directly to D7.

## Soldering sequence

1. **Practice on scrap.** Check that the stripper removes insulation without cutting strands. Clean and tin a small chisel tip. Use electronics flux and the solder maker's recommended setting. For typical lead-free electronics solder try around 340–350 °C initially. Use extraction, eye protection and a heat mat. Do not solder with the battery on the bench.
2. **Prepare the loom.** Start with 80 mm LCD leads, 75 mm key leads and enough piezo wire to reach the right bay. Dry-fit first, allowing the case to open. Cut back excess before soldering. Photograph the pin labels. Put heat shrink on before joining a splice. A single wire from the GND pad to a short insulated ground bus is easier than several wires at the same pad.
3. **Make one joint.** Strip about 1.5 mm, twist and lightly tin. Clamp the board. Apply a small amount of solder to the pad, place the tinned lead against it and heat both until the solder flows. Remove heat and hold still while cooling. If it does not wet within a couple of seconds, let the pad cool, clean and try again. Prolonged heating can lift these pads.
4. **Inspect immediately.** No loose strands, balls or bridges. Gently tug the insulated wire. Verify the net with a meter, then check adjacent pads for unintended shorts. A momentary charging beep across a supply is different from a sustained short. Resolve any ambiguity before power. Insulate splices individually and keep heat away from the TFT flex, case and pouch.
5. **Stage the tests.** Bare-board upload, screen, single key, other two keys, then piezo. Unplug between changes. With USB only, inspect the border and colours. A should bring up FEED, B should show food and C should cancel. Verify buttons with the bridge installed, before closing the shell.
6. **Check mechanical stops.** With screws removed, seat both shells freely. If any cap is held down, inspect its bore, flange, bridge seating and switch height. Check that the USB plug enters straight without moving the board. Bond the controller only after this check. Respect the full cure time on the RTV label.
7. **Add the protected cell last.** See page 8. If you cannot safely reach the recessed contacts to measure voltage, use a matching insulated test adapter or seek help. Never probe a live cell in continuity or current mode. Never rely on wire colour, route anything over the pouch under the guard, or pinch a lead. Keep a USB-only build if any check fails.

## Record the first power-up

- [ ] Reset produces a full white border with red, green and blue bars.
- [ ] LCD VCC against ground is about 3.3 V. No heat, smell or resets.
- [ ] B pets, A cycles, C exits. All keys spring back.
- [ ] Mute and clock settings survive standby followed by a USB restart.
- [ ] Battery and connector polarity checked against both board markings and the manufacturer's diagram.
- [ ] Guard rests directly on its four posts and the case seats without screw pressure.
- [ ] Supervised charging and operation observed. Record measured run time separately from the game's protective-rest behaviour.

Build date __________    PCB revision __________    Filament __________    Notes ____________________
