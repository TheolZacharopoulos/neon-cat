"""Rebuild docs/Build.pdf and docs/Wiring.png with ReportLab and PyMuPDF."""
from pathlib import Path
import fitz
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.lib.utils import simpleSplit
from reportlab.lib.styles import getSampleStyleSheet
import os
os.chdir(Path(__file__).resolve().parents[1])
c=Canvas('docs/Build.pdf',pagesize=A4)
c.setTitle('Neon Cat | Build manual | B02')
c.setAuthor('Neon Cat project')
ink='192D2E';gray='455C5F';green='17584D';lime='9BFF34';amber='FFB527';pale='E9F3EC';line='CEDBD6';white='FFFFFF';cream='FFF1CF';red='B53939';blue='315C89'
def fill(k): c.setFillColor(HexColor('#'+k))
def stroke(k,w=.2): c.setStrokeColor(HexColor('#'+k));c.setLineWidth(w*mm)
def box(x,y,w,h,k,r=0,border=None):
 fill(k);stroke(border or k);c.roundRect(x*mm,(297-y-h)*mm,w*mm,h*mm,r*mm,stroke=bool(border),fill=1)
def dot(x,y,r,k,border=None):
 fill(k);stroke(border or k);c.circle(x*mm,(297-y)*mm,r*mm,stroke=bool(border),fill=1)
def rule(x,y,u,v,col=line,w=.25):
 stroke(col,w);c.line(x*mm,(297-y)*mm,u*mm,(297-v)*mm)
def t(x,y,s,size=10,f='n',col=ink,align='l'):
 face={'n':'Helvetica','b':'Helvetica-Bold','m':'Courier-Bold'}[f]
 w=stringWidth(s,face,size)/mm
 if align=='c':x-=w/2
 if align=='r':x-=w
 if x+w>201:print('over x',pg,s)
 c.setFont(face,size);fill(col);c.drawString(x*mm,(297-y)*mm,s)
def para(x,y,s,w=174,size=10.4,lh=5,col=gray):
 for row in simpleSplit(s,'Helvetica',size,w*mm):
  t(x,y,row,size,'n',col);y+=lh
 return y
def pic(f,x,y,w,h):c.drawImage(f,x*mm,(297-y-h)*mm,w*mm,h*mm,mask='auto')
def page(num,cat,title,desc):
 global pg
 pg=num
 if pg>1:c.showPage()
 box(0,0,210,4,lime)
 t(16,16,'NEON CAT    /    B02',10,'m',green);t(194,16,cat.upper(),9,'m',green,'r')
 rule(16,21,194,21)
 t(16,35,title,23,'b')
 para(16,44,desc,177,10.6)
 rule(16,277,194,277)
 t(16,284,'XIAO ESP32-C5     /     240 x 240 IPS     /     DIMENSIONS IN MM',8,'m',gray)
 t(194,284,'%02d  /  10'%num,9,'m',green,'r')
def sub(x,y,s):t(x,y,s,13,'b',green)
def step(y,n,label,s):
 box(16,y-5,10,8,ink,2);t(21,y+.5,str(n),10,'m',lime,'c')
 sub(31,y,label);return para(31,y+7,s,161)+5
def note(y,head,s,h=24,warn=False):
 box(16,y,178,h,cream if warn else pale,2)
 t(21,y+8,head,10.6,'b',ink)
 end=para(21,y+14,s,167,9.7,4.4)
 if end>y+h+2:print('note over',pg,end)
def rows(y,data,cols=(30,72),size=9.5,dy=9):
 for i,row in enumerate(data):
  box(16,y,178,dy,ink if not i else ('F0F5F2' if i%2 else 'FAFBFA'))
  for j,(x,s) in enumerate(zip((19,*cols),row)):
   face='b' if j<2 or not i else 'n'
   maxw=(list(cols)+[194])[j]-x-1
   fit=min(size,maxw*mm/stringWidth(s,'Helvetica-Bold' if face=='b' else 'Helvetica',1))
   if fit<7.7:print('small',pg,fit,s)
   t(x,y+dy/2+1.15,s,fit,face,white if not i else ink)
  y+=dy
 return y
page(1,'Start here','Build a little British Shorthair','A colour virtual pet with a neon green shell, two charcoal keys and one amber key. The front is deliberately blank. Everything runs offline on the XIAO.')
pic('docs/NeonCat.jpg',16,58,98,107.8)
sub(123,66,'What you will build')
for i,(a,b) in enumerate([('56 x 80 x 26 mm','Body without bezel or keys'),('80 x 80 pixels','Scaled threefold on the LCD'),('3 keys + piezo','Pet, feed, play and rest'),('USB-C first','Add the protected cell last')]):
 y=81+21*i;t(123,y,a,12,'b');para(123,y+6,b,70,9.5)
sub(16,180,'Build in this order')
for i,(a,b) in enumerate([('02  /  03','Collect parts and print the enclosure.'),('04  /  05','Wire the display and upload the firmware on USB power.'),('06  /  07','Install the controls, sounder, controller and display.'),('08','Check the battery harness, then close the case.'),('09  /  10','Set the clock, test the game and diagnose faults.')]):
 t(16,191+i*8,a,10,'m',green);t(48,191+i*8,b,10.4)
note(235,'Prototype status    /    read before ordering','The firmware compiled and the geometry and game logic passed software checks. No physical unit has been assembled or electrically tested. Confirm sizes, board revision, polarity and clearances as you go. Stop if anything binds, heats up or differs from the diagrams.',34,True)
page(2,'Procurement','Parts and tools','Use the exact variants below. See docs/BOM.csv for supplier references and docs/Bench.md for soldering guidance, the complete net list and a printable checklist. Quantities are per device.')
rows(56,[('Qty','Order','Critical detail'),('1','Seeed Studio XIAO ESP32-C5','Bare board, no header pins. Keep USB-C accessible.'),('1','Waveshare 1.3inch LCD Module','ST7789 SPI, 31 x 45 board, 26 x 40 hole pattern, BL input.'),('3','Omron B3F-1000','6 x 6 momentary NO, 4.3 high, 6.5 x 4.5 pin grid.'),('1','Murata PKM13EPYH4000-A0','Passive 4 kHz piezo sounder, diameter 12.6, height 6.9.'),('1','330 ohm resistor','Axial 1/8 W or 1/4 W, in series with piezo.'),('1','USB-C data cable','Slim plug. Try it in the opening before bonding the board.'),('1','Adafruit 1578  /  portable','Protected 1S 3.7 V, 500 mAh, 29 x 36 x 4.75, JST-PH.'),('1','Adafruit 3814  /  portable','2-pin JST-PH 2.0 mm mating pigtail. Verify polarity.'),('4','ST2 x 16 screws','Rear to front. Thread forming for plastic, pan head.'),('4','ST2 x 4 screws + 4 washers','LCD. Washers 2.2 ID x 4.5 OD x 0.3 thick.'),('6','ST2 x 6 screws','Two for switch bridge, four for battery guard.')],(30,93),9.2,9)
sub(16,175,'Bench and consumables')
y=para(16,183,'Use 2 m of flexible 30 AWG insulated stranded hookup wire, OD at most 1.1 mm, in several colours. Get 0.3 m of 1.5 and 2.5 mm heat shrink, 6 mm polyimide tape, thin double-sided acrylic film, two 5 x 20 x 1 mm battery-safe foam strips and noncorrosive electronics-grade neutral-cure RTV silicone.')
y=para(16,y+3,'Use a temperature-controlled iron with a small chisel tip, 0.5 mm electronics solder, no-clean flux, braid, tip cleaner, IPA swabs, clamp, heat mat, fume extractor and eye protection. You also need a multimeter with fine insulated probes, tweezers, flush cutters, a wire stripper, calipers, a small matching screwdriver, a deburring tool, a craft knife and a pin vise with a 1.7 mm bit.')
y=para(16,y+3,'You need a computer, Arduino IDE 2, internet for setup and an FDM printer with slicer. See page 3 for filament. The printed bridge takes the switches directly. No custom PCB is required.')
print('p2',y)
note(245,'Check the screw family','All screws have 2 mm nominal outside thread diameter. Choose heads no wider than 4.2 mm and no taller than 1.9 mm. Use a hand driver. Ordinary machine screws need different mounting details.',25)
page(3,'Fabrication','Print and dry-fit','Import the six files from print/ in millimetres at 100%. Keep the supplied bed orientations. Allow about 50 g neon green PETG, 20 g charcoal and 2 g amber including setup waste.')
rows(56,[('Qty','STL filename','Colour and orientation'),('1','01_Front.stl','Neon green, outside face down.'),('1','02_Rear.stl','Neon green, back down.'),('1','03_Bezel.stl','Charcoal, flat side down.'),('3','04_Cap_print_three.stl','Two charcoal, one amber. Wide flange down.'),('1','05_Switch_bridge.stl','Charcoal. Guide ribs face up.'),('1','06_Cell_guard.stl','Charcoal. Print flat.')],(30,97),9.5,8.5)
y=para(16,124,'Start with a 0.4 mm nozzle, 0.2 mm layers, three walls, four top and bottom layers, 20% infill and the filament maker’s PETG profile. Try support-free. Inspect the rear counterbores in the slicer. Clear first-layer flare from the cap bores and ports. Test a screw in scrap with a 1.7 mm pilot first.')
# Actual size
box(18,151,56,80,'9DF64E',8,ink);box(27,158,38,38,ink,4);pic('art/Home.png',34.3,165.3,23.4,23.4)
for i in range(3):dot(33+13*i,213.5,3.7,amber if i==1 else ink)
t(46,238,'FACE   /   1:1',9,'m',green,'c')
box(85,151,31,45,'D4E1EF',1.5,blue)
for x in [87.5,113.5]:
 for y in [153.5,193.5]:dot(x,y,1.5,white,blue)
box(88.8,158.3,23.4,23.4,ink);t(100.5,171,'LCD',9,'m',white,'c')
for i in range(8):dot(91.61+2.54*i,193.5,.55,blue)
t(100.5,203,'PIN ROW',8,'m',blue,'c')
sub(125,155,'Check by hand')
para(125,164,'A cap should slide through each 8 mm bore and stop on its 9.8 mm flange. The button centres are 13 mm apart. A 7.4 mm stem leaves 0.3 mm radial play.',68,9.8)
para(125,196,'The bare LCD board should rest on four posts, without pressing its glass against the face. The 23.4 mm active area is approximate in this template. Centre the bezel with the LCD lit.',68,9.8)
for i in range(5):box(85+i*10,232,10,3,ink if i%2==0 else pale)
t(140,235,'50 mm scale check',8.5,'m')
note(247,'Print this page on A4 at Actual size','Measure the scale bar first. With the case empty, check both halves meet and the four holes align. Screw heads should recess. Never drill or trim plastic with the battery installed.',24)
page(4,'Electrical','Wiring diagram','XIAO component side up, USB-C at the top. Each horizontal line is one electrical connection. LCD labels identify nets, independent of their physical order on the module. All logic uses 3.3 V.')
box(70,63,70,89,ink,5);box(94,57,22,12,'CCD6D8',2,gray);t(105,65,'USB-C',9,'b',ink,'c')
box(94,80,22,50,'4C6665',2);t(105,101,'XIAO',11,'b',white,'c');t(105,108,'ESP32-C5',8,'b',white,'c')
L=[('D0 / 1','A   switch',green),('D1 / 0','B   switch',green),('D2 / 25','Unused',gray),('D3 / 7','LCD   CS',blue),('D4 / 23','LCD   DC',blue),('D5 / 24','LCD   RST',blue),('D6 / 11','330 ohm to piezo',green)]
R=[('5V','Unused',gray),('GND','Common GND',ink),('3V3','LCD   VCC',red),('D10 / 10','LCD   DIN',blue),('D9 / 9','C   switch',green),('D8 / 8','LCD   CLK',blue),('D7 / 12','LCD   BL',blue)]
for side,nets in enumerate([L,R]):
 for i,(name,net,k) in enumerate(nets):
  y=76+i*11
  dot(137 if side else 73,y,1.35,amber)
  t(134 if side else 76,y+1,name,8.5,'m',white,'r' if side else 'l')
  rule(138.5 if side else 71.5,y,151 if side else 59,y,k,.55)
  box(151 if side else 16,y-4,43,8,'EDF2F3',1.4)
  t(172.5 if side else 37.5,y+1.1,net,9,'b',k,'c')
t(105,158,'D label / GPIO number    |    D9 is a key input, no MISO wire',9,'m',green,'c')
# common ground branch
for i,(caption,src) in enumerate([('A','D0'),('B','D1'),('C','D9')]):
 x=17+i*29;t(x,174,src,9,'b');rule(x+6,173,x+9,173,green,.5)
 dot(x+10,173,.85,green);dot(x+19,173,.85,green);rule(x+10,173,x+18,169,green,.55);t(x+12,168,caption,9,'b')
 rule(x+19,173,x+22,173,green,.5);rule(x+22,173,x+22,185,ink,.45);dot(x+22,185,.75,ink)
t(106,174,'D6',9,'b');rule(112,173,116,173,ink,.4);box(116,170,15,6,cream,0,ink);t(123.5,174,'330 R',8,'m',ink,'c')
rule(131,173,135,173,ink,.4);box(135,169,18,8,pale,2,ink);t(144,174,'PIEZO',8,'b',ink,'c');rule(153,173,157,173,ink,.45);rule(157,173,157,185,ink,.45)
t(179,173,'LCD GND',8,'b',ink,'c');rule(179,175,179,185,ink,.45)
rule(20,185,188,185,ink,.65);t(20,191,'ONE GROUND BUS TO XIAO GND    /    NO EXTERNAL KEY RESISTORS',8.9,'m',green)
box(16,198,58,68,pale,3);t(45,205,'UNDERSIDE',9,'m',green,'c')
box(30,212,30,39,ink,3);box(39,209,12,6,'CBD6D5',1);t(45,220,'USB UP',7,'b',white,'c')
dot(42,239,1.6,white);dot(48,239,1.6,'FC6A58')
t(42,235,'-',11,'b',white,'c');t(48,235,'+',10,'b',white,'c')
for x,k,lab in [(42,ink,'BAT-'),(48,red,'BAT+')]:
 rule(x,241,x,255,k,.65);t(x+(-4 if x==42 else 4),260,lab,9,'m',k,'c')
sub(82,205,'Battery pads only')
y=para(82,213,'Turn the board over left to right, keeping the USB port at the top. On the referenced C5, BAT- is left and BAT+ is right. Compare the pad markings with the Seeed diagram linked on page 10.',111,10)
y=para(82,y+3,'Wire the unplugged mating pigtail to BAT+ and BAT-. The cell stays disconnected until page 8. Check the connector polarity with a meter. A matching plug does not guarantee polarity.',111,10)
t(82,265,'Keep the cell away from 5V and 3V3.',10.4,'b',red)
page(5,'Bench test','Get the screen running','Keep the battery disconnected throughout this test. Use a known USB data cable. Keep the work on a nonconductive mat and unplug USB before every wiring change.')
y=step(60,'01','Set up Arduino IDE 2','Install Arduino IDE 2 from arduino.cc/en/software. Open Preferences or Settings and add this line to Additional Boards Manager URLs. Leave other entries intact.')
box(31,y-3,163,9,pale,1);t(34,y+2.7,'https://espressif.github.io/arduino-esp32/package_esp32_index.json',9.7,'m',green)
y=step(y+15,'02','Install the board package','In Boards Manager, search for esp32 by Espressif Systems. Install 3.3.7. Select Tools > Board > esp32 > XIAO_ESP32C5. Use defaults. SPI and Preferences are included. Plug in the bare XIAO and select the new serial port under Tools > Port.')
y=step(y,'03','Upload the complete sketch','Unzip the project first. Open firmware/NeonCat/NeonCat.ino. Ensure Art.h, Panel.h, Pet.h and Ui.h remain beside it. Click Verify, then Upload. A successful upload checks the USB path. Unplug USB. If adding a portable cell, prepare only the empty pigtail as shown on page 8 before fixing the XIAO.')
y=step(y,'04','Wire the LCD','Remove the display standoffs. Use its eight labelled through-holes, leaving the rear socket empty. Start with eight 80 mm flexible leads. Label both ends, strip 1.5 mm, lightly tin the wire and pad, then reflow them together briefly. Keep insulation close. Work on the PCB back, protecting the glass and flex. Trim flush on the glass side.')
y=step(y,'05','Connect to the XIAO using page 4','Route through the lower edge of the display toward the XIAO. Trim to leave slack for opening the case. Solder each labelled lead to its matching castellated pad. Leave an insulated splice off GND for the three switches and sounder. Insulate all free ends. Use a 3.3 V supply from the board only.')
y=step(y,'06','Inspect and power on','With power removed, check end-to-end continuity on all eight nets. Inspect for solder bridges and a sustained near-zero reading between 3V3 and GND. Resolve shorts before connecting USB. On reset look for a white border and red, green, blue bars for about one second, then the grey cat. With no keys fitted, reset to wake after 45 seconds.')
print('p5',y)
note(246,'If upload fails','Hold BOOT, tap RESET, release BOOT, select the reappearing port and upload again. Tap RESET after upload. If the screen is blank or the border is clipped, see page 10 before gluing anything.',24)
page(6,'Controls','Build the button bridge','The three switches are wired directly. Keep the iron away from the plastic. Pre-wire the switches on the bench, then thread the insulated wires through the slots.')
box(16,55,178,54,pale,3)
for i in range(3):
 x=45+i*60
 box(x-12,65,24,24,ink,2);dot(x,77,6.6,gray);dot(x,77,4.7,white)
 for dx in [-13,13]:
  for dy in [-9,9]:box(x+dx-1.6,77+dy-1.6,3.2,3.2,'A7B3B7')
 dot(x-13,68,1.6,amber);dot(x+13,86,1.6,lime)
 rule(x-13,68,x-20,61,green,.6);rule(x+13,86,x+20,93,ink,.6)
 t(x-21,60,['D0','D1','D9'][i],8.5,'m',green,'c');t(x+20,97,'GND',8,'m',ink,'c')
 t(x,102,['A   /   LEFT','B   /   CENTRE','C   /   RIGHT'][i],9,'m',green,'c')
y=step(119,'01','Find a normally open pair','The drawing looks at the plungers from the player side. Test two diagonally opposite terminals. The meter must show open at rest and near zero when pressed. Do this for each switch. The second terminal on each internal contact stays unused.')
y=step(y,'02','Make the harness','Use three signal leads and three ground leads, initially 75 mm each. Solder one signal and one ground to the verified terminals, one wire per terminal. Keep each joint narrow enough for a 2.2 mm slot. Inspect for shorts and insulate exposed tails after threading them. Keep the 6.5 mm pin span horizontal across the two slots.')
y=step(y,'03','Seat and retain','Thread wires and legs through the ribbed side of the bridge. Seat all bases fully between the ribs. Secure the fixed sides with tiny fillets of electronics RTV. Keep silicone off the plungers. Allow full cure per product instructions. From the rear of the front shell, the left and right keys appear reversed. Label them first.')
y=step(y,'04','Wire the sounder and ground bus','Solder D6 through the 330 ohm resistor to the piezo positive or marked pin. Connect the other pin to GND. Sleeve both resistor leads and piezo joints. Fold leads sideways only beyond the base. Join the three key returns and piezo return to the LCD ground splice, then to XIAO GND. Insulate the splice.')
y=step(y,'05','Test on USB','Connect the three signal wires as shown. A should open FEED. B should show a bowl. C returns home. Check the short chirp. Unplug USB, then insert the three caps from inside, amber in the centre. Fasten the bridge with two 6 mm screws, ribs toward the keys. Each key should spring back freely.')
print('p6',y)
page(7,'Assembly','Populate the two halves','Lay the open shells side by side, top edges away from you. The front is face down on a soft cloth. The rear rests flat with the USB notch toward you. Work with both power sources disconnected.')
# Scaled, schematic inside views, USB down.
for cx in (58,152):
 box(cx-28,57,56,80,'9BEF57',8,green);box(cx-26.2,58.8,52.4,76.4,'CDF0B1',6)
 for x in [-22,22]:
  for y in [63,131]:
   dot(cx+x,y,2.7,'97CF6F',green);dot(cx+x,y,1,white)
box(42.5,64,31,45,blue,1.5)
for x in [45,71]:
 for y in [66.5,106.5]:dot(x,y,1.45,white)
box(48,65,20,6,white,1)
t(58,69,'SOCKET',6.6,'m',ink,'c');t(58,86,'LCD',11,'b',white,'c')
for i in range(8):dot(49.11+2.54*i,106.5,.65,amber)
box(34.2,113.5,47.6,12,gray,1.5)
for x in [37,79]:dot(x,119.5,1.2,white)
for i,l in enumerate('CBA'):
 dot(45+13*i,119.5,3.8,amber if i==1 else white);t(45+13*i,120.5,l,9,'m',ink,'c')
box(137.5,70.5,29,36,'FFC450',2)
t(152,87,'CELL',10,'b',ink,'c');t(152,92,'29 x 36',7.4,'m',ink,'c')
for x in [133.7,170.3]:
 for y in [75,102]:dot(x,y,2.6,green);dot(x,y,.9,white)
box(143.1,114,17.8,21,green,1.9);box(147.5,129.5,9,7,'BCCBCB',1)
t(152,124,'C5',9,'m',white,'c');dot(170.6,119.5,6.3,ink);t(170.6,120.5,'PZ',8,'m',white,'c')
box(130,111,8,15,white,1);t(134,119,'JST',7,'m',ink,'c')
t(58,144,'FRONT   /   INSIDE',9,'m',green,'c');t(152,144,'REAR   /   GUARD LIFTED',9,'m',green,'c')
y=step(153,'01','Display and bezel','Put the pin row toward the switches. Use four 4 mm screws and four washers on the PCB mounting holes. Tighten evenly only until seated. Do not bend the board or clamp the glass. Check a lit border again. Align the bezel on the outside using narrow acrylic tape strips away from the aperture.')
y=step(y,'02','Controller and sounder','Complete the empty battery harness on page 8 now if needed. Fit the XIAO USB down on its two ledges, metal shield up, battery wires through the centre. Check clearance under the board and plug in an unpowered cable to check alignment. Fix the two long outer edges to the guides with small silicone fillets, clear of pads and buttons. Centre the piezo sound hole over the rear port and bond around the rim only.')
y=step(y,'03','Plan the wire route','Allow full cure before moving the parts. Dress the LCD and key leads over the guard toward the controller, away from screw posts, socket and switch tails. Keep the JST pair in the lower left bay. Secure loose wires with polyimide tape. Leave enough slack to open the shell without pulling pads. Test-fit the empty guard with four 6 mm screws.')
print('p7',y)
note(249,'USB-only option','Leave out the cell and pigtail. Fit the empty guard, inspect the seam and use the closure instructions on page 8. Support the connector when plugging and unplugging.',22)
page(8,'Power and closure','Add portable power','The portable build uses a protected, prewired 1S LiPo. Keep it off the bench during soldering. Work on a clear, nonflammable surface. If unsure, run on USB and get experienced help with this page.')
note(55,'Do not solder to the pouch, cut live leads or charge an unknown cell','Check the board revision and charger first. The referenced Seeed schematic specifies 4.2 V and 200 mA. Adafruit 1578 specifies 500 mA maximum. Stop if your parts differ or the pack is swollen, hot, damaged or leaking.',29,True)
y=step(96,'01','Prepare the empty harness before bonding the board','With USB and battery disconnected, identify the two underside BAT pads as on page 4. Map the unplugged mating connector to its wires by continuity. Check the keyed mating position. Trim only the empty pigtail to reach the lower left pocket with slack. Solder the positive conductor to BAT+ and negative to BAT-. Insulate each joint. Inspect for bridges.')
y=step(y,'02','Independently verify polarity','Set the meter to DC volts, with leads in COM and V, never the current input. Use insulated fine probes on the separate battery connector without bridging the contacts. Verify positive voltage with red on the contact that will mate to BAT+. Never use continuity on the cell. Do not connect if uncertain, reversed, above 4.2 V or below 3.0 V.')
y=step(y,'03','Check for pressure before fitting the pack','First try a 29 x 36 x 4.75 mm card dummy on 1 mm foam. The guard underside sits 8.5 mm above the rear floor. Allow at least 2 mm clear above the thickest point including tape and protection PCB. Check the leads can exit clear of the guard edge. Never force, puncture or compress a pouch.')
y=step(y,'04','Fit the guard and test','With the pack unplugged, secure it on two battery-safe foam strips, centred between the four posts with leads down. Keep the wire exit free. Install the guard with four 6 mm screws. Check it rests on all posts. Plug the JST pair in with USB removed. Check for normal startup. Disconnect immediately if heat or odour develops and it is safe to do so.')
y=step(y,'05','Close and charge','Check the seam closes freely by hand. Use four 16 mm screws from the back in a diagonal pattern. Stop on resistance. Use a standard regulated 5 V USB supply through USB-C only. Supervise the first and all subsequent charges on a nonflammable surface at room temperature. Do not charge unattended or overnight. For storage, unplug USB and disconnect the JST by its housing.')
print('p8',y)
page(9,'Operation','Care for your cat','Looking at the screen, A is the left charcoal key, B is the amber centre key and C is the right charcoal key. The first boot starts at 12:00. No phone, Wi-Fi account or network is needed.')
for i,s in enumerate(['Home','Pet','Feed','Play','Sleep']):
 x=16+i*36.6;pic('art/'+s+'.png',x,56,31.6,31.6);t(x+15.8,94,s.upper(),8.7,'m',green,'c')
rows(101,[('From home','Select','What happens'),('B','Pet','A heart appears and joy increases.'),('A, B','Feed','Food increases by 40, up to 100.'),('A twice, B','Play','A bouncing ball adds joy and costs 8 energy.'),('A x 3, B','Sleep','Rest for up to two hours. C wakes the cat from Home.'),('A x 4, B','Stats','Food, joy, rest and the powered day count. C exits.'),('A x 5, B','Clock','A increments. B advances hours to minutes, then saves.'),('A x 6, B','Mute / unmute','Toggle the piezo chirp. The menu shows the next action.'),('A x 7, B','Pet','A cycles around. C dismisses a menu without choosing.')],(51,87),9.5,8.5)
sub(16,190,'A weekend away')
y=para(16,198,'For 12 hours after care the cat uses food and energy normally. For the next 12 hours needs change at half speed. After 24 hours it goes into protective rest. The clock keeps running. No need falls below 5 and there is no death state. After a long absence, B feeds directly. Check Stats to see what else the cat needs.')
sub(16,226,'Power and saves')
y=para(16,234,'The LCD turns off after 45 seconds. Hold any key for about half a second and release to wake. The wake press is consumed. The controller checks buttons by timer during light sleep. This is a soft standby, so the battery still discharges. Battery life has not been measured.')
y=para(16,y+2,'Changed values save on entry to standby and roughly every 30 minutes. Wait for standby before unplugging. Full power loss pauses the simulation. The last saved clock can drift or lag. Reset it if needed. A weekend of game survival does not guarantee 72 hours on one charge.')
print('p9',y)
page(10,'Commissioning','Check the finished build','Tick each box on a printed copy. Repeat the USB checks after any repair. Disconnect the battery and USB before probing continuity, changing solder joints or cleaning the enclosure.')
for i,s in enumerate(['Cap travel is free, the glass is clear and the USB plug enters straight.','USB startup shows red, green and blue left to right with a complete white border.','Each key gives one action. B displays a heart, A opens Feed, C cancels.','Clock mode accepts changes. Stats changes after care. Sound can be muted.','The screen sleeps after 45 seconds. A held key wakes it without taking an action.','With the battery absent, a USB restart after standby restores the saved settings.','Portable build only: polarity, slack, guard gap and supervised charge checked.']):
 y=59+i*8;box(16,y-3.5,4,4,white,.6,green);t(24,y,s,10)
sub(16,124,'Find the fault')
rows(130,[('Symptom','Check','Action'),('No serial port','Data cable','Try another USB data lead, then BOOT and RESET on page 5.'),('No picture','VCC, GND, BL','Check 3.3 V and D7 high while awake. Verify CS, DC and RST.'),('Noise or streaks','SPI wires','Shorten CLK and DIN. Try SPI_HZ = 10000000 in Panel.h.'),('Clipped or rotated','Panel.h','Try ROTATION 0, 1, 2 or 3. Recompile and check the border.'),('Red looks blue','Panel.h','Toggle BGR. For a negative image, toggle INVERT instead.'),('Key stuck','Switch pair','Check for a common pair or a trapped flange. Test off case.'),('Silent','Mute setting','Check D6, series resistor and passive piezo. Never use a motor.'),('USB drops out','Standby','Light sleep may interrupt USB. Reset, then upload promptly.'),('Case will not shut','Wire routing','Reopen. Inspect leads, solder tails, screw lengths and cell gap.')],(55,89),9,8)
sub(16,221,'Manufacturer references')
links=[('Seeed Studio    /    pin map and battery pad orientation','https://wiki.seeedstudio.com/xiao_esp32c5_getting_started/'),('Seeed Studio    /    schematic, charger circuit on power sheet','https://files.seeedstudio.com/wiki/XIAO_ESP32C5/res/Seeed_Studio_XIAO_ESP32C5.pdf'),('Waveshare    /    interface and module schematic','https://www.waveshare.com/wiki/1.3inch_LCD_Module'),('Waveshare    /    board dimensions and mounting pattern','https://www.waveshare.com/img/devkit/LCD/1.3inch-LCD-Module/1.3inch-LCD-Module-size.jpg'),('Adafruit    /    protected 500 mAh cell and charge specification','https://www.adafruit.com/product/1578'),('Adafruit    /    2-pin mating lead','https://www.adafruit.com/product/3814')]
for i,(caption,url) in enumerate(links):
 y=230+6.6*i;t(16,y,caption,9.7,'b',blue);t(194,y,'OPEN  >',8.4,'m',green,'r')
 c.linkURL(url,(16*mm,(296-y)*mm,194*mm,(302-y)*mm),relative=0)
c.save()
doc=fitz.open('docs/Build.pdf')
doc[3].get_pixmap(matrix=fitz.Matrix(2.5,2.5)).save('docs/Wiring.png')
