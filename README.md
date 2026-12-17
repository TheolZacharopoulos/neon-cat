# Neon Cat

An offline virtual pet for the **Seeed Studio XIAO ESP32-C5**. A grey British Shorthair with amber eyes lives on a 240 × 240 colour display. Three switches sit under two charcoal buttons and a centre button that matches the cat’s eyes.

<img src="docs/NeonCat.jpg" width="460" alt="Unbranded neon green handheld with the cat on screen">

## Build B02

**[Start with the illustrated build manual](docs/Build.pdf)** · [Bench checklist](docs/Bench.md) · [Bill of materials](docs/BOM.csv) · [Wiring diagram](docs/Wiring.png) · [Print files](print) · [STEP model](model)

This is a digitally checked prototype. No physical assembly, electrical, runtime or print validation has been performed. Confirm the parts and clearances in the guide. Begin on USB with the battery disconnected. Never use the screws to force the housing shut.

1. Print one of each STL except **04**, which needs **three** copies. The case measures 56 × 80 × 26 mm excluding buttons and bezel. Use a headerless XIAO and the specified 31 × 45 mm Waveshare board.
2. Install Arduino IDE 2 and **esp32 by Espressif Systems 3.3.7**. Select **XIAO_ESP32C5**, open [NeonCat.ino](firmware/NeonCat/NeonCat.ino) with all its headers present, and follow the staged USB tests.
3. Check all three keys, the colour bars, sound, standby and saved data before fitting a protected battery. The manual describes the separate battery harness, measurements and charging limits.

### Playing

A (left) cycles the menu starting at Feed. B (middle) chooses or pets the cat from Home. C (right) dismisses a menu or wakes a sleeping cat from Home. Choose Clock to set local time and Stats to check needs. After 45 seconds the display sleeps. Hold a key briefly and release to resume.

After 12 unattended hours, the simulation halves its rate. At 24 hours it protects the cat indefinitely. Time advances while powered, including light sleep. Unpowered time is paused. The clock is local and can drift. The save is updated on standby and periodically, so abruptly losing power can lose recent changes.

**[Download the offline preview](docs/Preview.html)** and open it locally with WebGL enabled. It shows the rotatable enclosure and a four-action interaction sketch. The firmware adds clock adjustment, status, mute, real-time needs and persistence. The preview includes Three.js r160 with its MIT notice embedded.

### Developer commands

Run these from the project root on Linux or macOS with Arduino CLI, Python 3.12 and a C++17 compiler. The included headers and meshes are ready to use. Regeneration is optional.

```sh
INDEX=https://espressif.github.io/arduino-esp32/package_esp32_index.json
arduino-cli core update-index --additional-urls "$INDEX"
arduino-cli core install esp32:esp32@3.3.7 --additional-urls "$INDEX"
arduino-cli compile -b esp32:esp32:XIAO_ESP32C5 firmware/NeonCat
arduino-cli board list
# Replace PORT with the serial port reported above
arduino-cli upload -b esp32:esp32:XIAO_ESP32C5 -p PORT firmware/NeonCat
c++ -std=c++17 -Wall tests/test.cpp -o /tmp/neon-test && /tmp/neon-test
```

To rebuild CAD or art, work on a copy. The scripts overwrite the generated assets.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install cadquery==2.7.0 trimesh==5.2.5 Pillow playwright
python -m playwright install chromium
python source/case.py
python tests/check_meshes.py
python tools/art.py
```

- [case.py](source/case.py) uses millimetres. Origin at the rear centre, +Y toward the top, +Z toward the player. The STEP includes simplified reference envelopes. Wires, pierced terminals, tape and fasteners are excluded. Exported STL files are in bed orientation.
- [cat.js](source/cat.js) draws the scene at 80 × 80. The art script samples fifteen frames and exports five PNGs and a native RGB565 header. The firmware replaces the painted status strip with live values.
- [Panel.h](firmware/NeonCat/Panel.h) controls SPI, colour order, panel inversion and rotation. [Pet.h](firmware/NeonCat/Pet.h) holds the simulation and [Ui.h](firmware/NeonCat/Ui.h) handles drawing. The interactive preview and manual are snapshots of B02.

To regenerate the printable manual and standalone wiring image, install ReportLab and PyMuPDF and run `python tools/manual.py`. The [bench card](docs/Bench.md) gives soldering tips, clearance targets and an electrical checklist. The case is designed for low-profile direct wiring. Do not mount upright headers or the supplied LCD standoffs inside the shell.
