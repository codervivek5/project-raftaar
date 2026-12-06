import cairosvg
W,H=1640,1000
o=[]
def box(x,y,w,h,title,sub="",fill="#f8fafc",stroke="#334155"):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
    o.append(f'<text x="{x+w/2}" y="{y+24}" text-anchor="middle" font-size="17" font-weight="700" fill="#0f172a">{title}</text>')
    for i,s in enumerate(sub.split("|") if sub else []):
        o.append(f'<text x="{x+w/2}" y="{y+44+i*17}" text-anchor="middle" font-size="13" fill="#475569">{s}</text>')
def line(pts,c,w=3,dash=None):
    d=" ".join(f"{x},{y}" for x,y in pts)
    da=f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<polyline points="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"{da}/>')
def dot(x,y,c): o.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{c}"/>')
def t(x,y,s,a="start",sz=12,c="#0f172a",b=False):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{sz}" fill="{c}"{" font-weight=\"700\"" if b else ""}>{s}</text>')
def gnd(x,y):
    o.append(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+12}" stroke="#111" stroke-width="2.5"/>')
    for i,hw in enumerate([10,6,2]):
        o.append(f'<line x1="{x-hw}" y1="{y+12+i*4}" x2="{x+hw}" y2="{y+12+i*4}" stroke="#111" stroke-width="2.5"/>')
RED="#dc2626";ORG="#ea580c";PUR="#9333ea";BLU="#2563eb";GRN="#16a34a";BLK="#111"

t(W/2,40,"RC Car Wiring Diagram – ESP32 + TB6612FNG + 2S 18650","middle",24,b=True)
t(W/2,64,"Saare parts kaise jude hain (core parts solid boxes, optional add-ons dashed)","middle",14,"#475569")

# Battery
box(40,110,220,170,"Battery pack","2 × 18650 (Samsung 25R)|series holder|7.4 V (full 8.4 V)",fill="#fef2f2",stroke=RED)
for y,l,c in [(225,"B−",BLK),(250,"BM (beech ka joint)",GRN),(270,"B+",RED)]: pass
# BMS
box(340,110,200,170,"2S BMS 10A","protection board",fill="#fff7ed",stroke=ORG)
for y,lab,c in [(185,"B−",BLK),(215,"BM",GRN),(245,"B+",RED)]:
    line([(260,y),(340,y)],c); dot(260,y,c); dot(340,y,c); t(348,y+4,lab,sz=12,b=True); t(252,y+4,{"B−":"−","BM":"mid","B+":"+"}[lab],"end",12)
t(345,y+0,"")
# BMS outputs
t(532,165,"P+","end",12,b=True); t(532,255,"P− (GND)","end",12,b=True)
dot(540,160,RED)
line([(540,250),(560,250),(560,262)],BLK); dot(540,250,BLK); gnd(560,262)
# charger
box(340,330,200,110,"USB-C 2S charger","8.4 V, 2 A|input: 5 V phone charger",fill="#fff7ed",stroke=ORG)
line([(500,330),(500,300),(548,300),(548,160)],RED); dot(548,160,RED)
t(505,320,"OUT+",sz=11)
line([(340,400),(310,400)],BLK); dot(340,400,BLK); t(346,404,"OUT−",sz=11); gnd(310,400)
t(440,460,"Charge karte waqt switch OFF rakhein","middle",12,"#b91c1c",True)
# switch
line([(540,160),(565,160)],RED)
box(565,130,80,60,"ON/OFF","switch",fill="#fff",stroke="#334155")
line([(645,160),(1410,160)],RED)
t(1000,150,"BAT+ after switch (7.4–8.4 V)","middle",13,RED,True)
# buck
box(680,220,170,100,"MP1584 buck","set OUT = 5.0 V|(pehle multimeter se)",fill="#fff7ed",stroke=ORG)
line([(765,160),(765,220)],RED); dot(765,160,RED); t(771,212,"IN+",sz=11)
line([(850,290),(880,290)],ORG); dot(850,290,ORG); t(865,280,"5V","middle",11,ORG,True)
gnd(800,320)
# ESP32
box(880,220,230,520,"ESP32 Dev Board","30-pin, CP2102, USB-C",fill="#eff6ff",stroke=BLU)
t(888,295,"VIN (5V)",sz=12,b=True); gnd(995,740)
# right pins to TB6612
pins=[(300,"GPIO25","PWMA"),(335,"GPIO26","AIN1"),(370,"GPIO27","AIN2"),(405,"GPIO14","PWMB"),(440,"GPIO33","BIN1"),(475,"GPIO32","BIN2"),(510,"GPIO13","STBY")]
for y,a,b in pins:
    line([(1110,y),(1240,y)],BLU,2.5); dot(1110,y,BLU); dot(1240,y,BLU)
    t(1104,y+4,a,"end",12,b=True); t(1248,y+4,b,sz=12,b=True)
line([(1110,560),(1240,560)],PUR); dot(1110,560,PUR); dot(1240,560,PUR); t(1104,564,"3V3","end",12,b=True); t(1248,564,"VCC",sz=12,b=True)
# TB6612
box(1240,220,190,400,"TB6612FNG","motor driver",fill="#f0fdf4",stroke=GRN)
line([(1410,160),(1410,220)],RED); dot(1410,160,RED); t(1420,266,"VM","end",12,b=True)
gnd(1335,620)
# motors
box(1470,250,160,100,"Drive motor","peeche ke pahiye",fill="#fff",stroke="#334155")
box(1470,420,160,100,"Steering motor","ya tank-style|right motor",fill="#fff",stroke="#334155")
for y,l in [(280,"AO1"),(320,"AO2")]:
    line([(1430,y),(1470,y)],"#64748b"); dot(1430,y,"#64748b"); t(1424,y+4,l,"end",12,b=True)
for y,l in [(450,"BO1"),(490,"BO2")]:
    line([(1430,y),(1470,y)],"#64748b"); dot(1430,y,"#64748b"); t(1424,y+4,l,"end",12,b=True)
# battery divider
box(620,350,190,70,"Voltage divider","100 kΩ / 47 kΩ",fill="#fff",stroke="#334155")
line([(660,160),(660,350)],RED); dot(660,160,RED); dot(660,350,RED)
line([(810,385),(880,385)],BLU,2.5); dot(880,385,BLU); t(888,389,"GPIO34",sz=12,b=True)
t(715,436,"battery level padhne ke liye","middle",11,"#475569")
# add-ons (dashed)
adds=[(455,"SG90 servo","signal • 5V • GND",[(480,"GPIO18")]),
      (530,"HC-SR04","5V • GND|ECHO via 1k/2k divider",[(550,"GPIO19 ← TRIG"),(580,"GPIO21 ← ECHO")]),
      (615,"Headlights","2 LEDs + 220 Ω each",[(635,"GPIO22"),(660,"GPIO23")]),
      (690,"Speed sensor","LM393 slot type",[(715,"GPIO35")])]
for y,title,sub,ps in adds:
    o.append(f'<rect x="620" y="{y}" width="190" height="{62 if len(sub.split("|"))>1 else 55}" rx="10" fill="#fff" stroke="#64748b" stroke-width="2" stroke-dasharray="6 4"/>')
    t(715,y+22,title,"middle",15,b=True)
    for i,s in enumerate(sub.split("|")): t(715,y+39+i*14,s,"middle",11,"#475569")
    for py,lab in ps:
        line([(810,py),(880,py)],BLU,2.5,"6 4"); dot(880,py,BLU); t(888,py+4,lab.split(" ")[0],sz=12,b=True)
# camera
o.append('<rect x="1240" y="660" width="190" height="80" rx="10" fill="#fff" stroke="#64748b" stroke-width="2" stroke-dasharray="6 4"/>')
t(1335,684,"ESP32-CAM","middle",15,b=True); t(1335,702,"alag board • 5V + GND","middle",11,"#475569"); t(1335,718,"apna Wi-Fi video stream","middle",11,"#475569")
# legend
ly=820
o.append(f'<rect x="40" y="{ly-30}" width="1560" height="170" rx="10" fill="#f8fafc" stroke="#cbd5e1"/>')
t(60,ly,"Wire colours",sz=15,b=True)
items=[(RED,"Battery + (7.4–8.4 V)"),(ORG,"5 V (buck se)"),(PUR,"3.3 V (ESP32 se logic)"),(BLU,"Signal (GPIO)"),("#64748b","Motor wires"),(BLK,"GND")]
for i,(c,l) in enumerate(items):
    x=60+i*250; line([(x,ly+25),(x+40,ly+25)],c,4); t(x+50,ly+29,l,sz=13)
line([(60,ly+55),(100,ly+55)],BLU,3,"6 4"); t(110,ly+59,"Optional add-on (baad mein)",sz=13)
gnd(330,ly+45); t(350,ly+59,"= sab GND ek common point par jodein (BMS P−)",sz=13)
t(60,ly+95,"Dhyan dein: GPIO 0, 2, 4, 5, 12, 15 (boot pins) aur 6–11 (flash) use na karein.  Servo, HC-SR04 aur ESP32-CAM ko 5 V buck output se power dein.  Motor ulta chale to uske do wire swap karein.",sz=13,c="#334155")
t(60,ly+118,"Pin numbers suggested hain – firmware inhi ke hisaab se likha jayega. Diagram scale mein nahi hai.",sz=12,c="#64748b")

svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial, sans-serif"><rect width="100%" height="100%" fill="#ffffff"/>'+"".join(o)+'</svg>'
open("../../docs/images/rc-car-wiring-diagram.svg","w").write(svg)
cairosvg.svg2png(bytestring=svg.encode(),write_to="../../docs/images/rc-car-wiring-diagram.png",output_width=W*2,output_height=H*2)
print("ok")
