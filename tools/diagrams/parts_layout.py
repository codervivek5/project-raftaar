import cairosvg
W,H=1800,1100
o=[]
def R(x,y,w,h,f,s="#1f2937",rx=6,sw=2,dash=None,op=1):
    d=f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{s}" stroke-width="{sw}" opacity="{op}"{d}/>')
def T(x,y,s,a="start",sz=14,c="#0f172a",b=False):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{sz}" fill="{c}"{" font-weight=\"700\"" if b else ""}>{s}</text>')
def L(pts,c,w=2,dash=None):
    d=f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<polyline points="{" ".join(f"{x},{y}" for x,y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{d}/>')
def C(x,y,r,f,s="none",sw=0): o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>')
def label(px,py,tx,ty,title,sub,a="start",num=None):
    L([(px,py),(tx,ty)],"#64748b",1.5); C(px,py,4,"#0f172a")
    T(tx+(6 if a=="start" else -6),ty-4,title,a,15,b=True); 
    if sub: T(tx+(6 if a=="start" else -6),ty+14,sub,a,12,"#475569")

o.append('<defs><linearGradient id="body" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e2e8f0"/><stop offset="1" stop-color="#cbd5e1"/></linearGradient>'
         '<linearGradient id="cell" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#60a5fa"/><stop offset=".5" stop-color="#1d4ed8"/><stop offset="1" stop-color="#1e3a8a"/></linearGradient></defs>')
o.append('<g transform="translate(180,40)">')
T(W/2-180,0,"RC Car – kaunsa part kahan lagega (upar se view)","middle",26,b=True)
T(W/2-180,26,"Peeche  ←  car  →  Aage   •   solid = core parts, dashed = optional add-ons","middle",14,"#475569")

# wheels
for x in (330,1070):
    for y in (230,710):
        R(x,y,170,70,"#1f2937",rx=14,s="#111")
        for k in range(6): L([(x+18+k*27,y+8),(x+18+k*27,y+62)],"#374151",3)
# axles
L([(415,300),(415,710)],"#6b7280",8); L([(1155,300),(1155,710)],"#6b7280",8)
# chassis
o.append('<path d="M300,300 L1210,300 Q1300,300 1320,380 L1330,500 L1320,620 Q1300,700 1210,700 L300,700 Q250,700 250,650 L250,350 Q250,300 300,300 Z" fill="url(#body)" stroke="#334155" stroke-width="3"/>')
T(275,505,"PEECHE","middle",13,"#64748b",True)
o.append('<text x="1268" y="505" text-anchor="middle" font-size="13" fill="#64748b" font-weight="700">AAGE</text>')

# drive motor + gearbox at rear axle
R(370,440,90,120,"#a3a3a3",rx=10); C(415,500,26,"#d4d4d4","#525252",2); T(415,505,"M","middle",18,"#1f2937",True)
# battery pack
R(500,410,290,150,"#fff7ed","#ea580c",rx=8,sw=2)
for i,y in enumerate((425,490)):
    R(515,y,255,55,"url(#cell)",rx=26,s="#1e3a8a"); R(765,y+17,10,21,"#cbd5e1",rx=2,s="#475569",sw=1)
    T(640,y+33,"18650  3.7V","middle",13,"#fff",True)
# BMS on pack
R(560,575,140,40,"#065f46","#022c22",rx=4); T(630,600,"BMS","middle",13,"#fff",True)
# charger port at rear edge
R(262,590,70,50,"#7c2d12","#431407",rx=4); R(250,605,16,20,"#d1d5db",rx=3,s="#374151",sw=1); T(297,620,"CHG","middle",11,"#fff",True)
# switch on side
R(520,315,70,40,"#111827","#000",rx=6); R(535,322,25,26,"#f97316",rx=4,s="#000",sw=1)
# ESP32
R(830,330,220,95,"#1e293b","#0f172a",rx=6); R(855,345,90,65,"#94a3b8",rx=3,s="#475569"); T(900,382,"ESP32","middle",13,"#0f172a",True)
for k in range(14): R(840+k*14.5,332,6,6,"#fbbf24",rx=1,s="none",sw=0); R(840+k*14.5,417,6,6,"#fbbf24",rx=1,s="none",sw=0)
R(1040,360,16,30,"#d1d5db",rx=2,s="#475569",sw=1)
# TB6612
R(840,580,100,80,"#b91c1c","#7f1d1d",rx=4); R(870,605,40,30,"#111",rx=2); T(890,675,"","middle")
# buck
R(965,580,95,80,"#1d4ed8","#1e3a8a",rx=4); C(1040,600,8,"#f59e0b","#78350f",1)
# steering motor front
R(1110,450,90,100,"#a3a3a3",rx=10); C(1155,500,22,"#d4d4d4","#525252",2); T(1155,505,"S","middle",18,"#1f2937",True)
# ultrasonic on front bumper (dashed = optional)
R(1300,450,40,100,"#0e7490","#164e63",rx=4,dash="5 3"); C(1320,472,15,"#cbd5e1","#334155",2); C(1320,528,15,"#cbd5e1","#334155",2)
# headlights
for y in (345,655): C(1300,y,11,"#fef08a","#ca8a04",2); o.append(f'<path d="M1312,{y} l40,-14 l0,28 z" fill="#fde68a" opacity=".55"/>')
# camera
R(1150,345,70,60,"#111827","#000",rx=6,dash="5 3"); C(1185,375,16,"#1e293b","#64748b",3); C(1185,375,6,"#60a5fa")
# servo optional
R(1105,590,70,45,"#2563eb","#1e3a8a",rx=4,dash="5 3"); T(1140,618,"SG90","middle",11,"#fff",True)
# speed sensor optional near rear wheel
R(520,640,46,34,"#334155","#0f172a",rx=3,dash="5 3")
# wires (simplified)
L([(775,452),(800,452),(800,335),(590,335)],"#dc2626",4)
L([(520,335),(505,335),(505,395),(815,395),(815,600),(840,600)],"#dc2626",4)
L([(940,600),(965,600)],"#dc2626",4)
L([(1010,580),(1010,450),(1050,450),(1050,425)],"#ea580c",4) # 5V to ESP32
L([(900,425),(900,580)],"#2563eb",4); L([(915,425),(915,580)],"#2563eb",4)  # signals
L([(840,645),(805,645),(805,688),(415,688),(415,560)],"#6b7280",4)   # to drive motor
L([(940,620),(1080,620),(1080,500),(1110,500)],"#6b7280",4) # to steering motor

# labels
label(415,480,230,400,"Drive motor + gearbox","peeche ke pahiye ghumata hai","end")
label(300,615,230,640,"USB-C 2S charger","port body ke peeche/side mein","end")
label(555,335,520,200,"ON/OFF switch","","end")
label(645,440,700,150,"Battery: 2 × 18650 (7.4 V)","Samsung 25R, series holder","start")
label(940,350,940,200,"ESP32 board (dimaag)","Wi-Fi + Bluetooth","start")
label(1185,355,1240,120,"ESP32-CAM (optional)","FPV video, aage dekhta hua","start")
label(1300,345,1380,280,"Headlights (LED)","GPIO22 / GPIO23","start")
label(1340,470,1400,430,"HC-SR04 (optional)","front bumper, auto-brake","start")
label(1200,530,1400,585,"Steering motor","ya SG90 servo","start")
label(1175,605,1400,655,"SG90 servo (optional)","proportional steering","start")
label(630,615,630,830,"2S BMS","battery pack ke saath","start")
label(543,674,543,890,"Speed sensor (optional)","pahiye ke encoder disc par","start")
label(1012,660,1012,830,"MP1584 buck (5 V)","ESP32, servo, sensor ko power","start")
label(890,660,890,890,"TB6612FNG motor driver","dono motors chalata hai","start")
o.append('</g>')
# legend
y=1070
for i,(c,l) in enumerate([("#dc2626","Battery + (7.4 V)"),("#ea580c","5 V"),("#2563eb","Signal"),("#6b7280","Motor wires")]):
    L([(40+i*240,y),(80+i*240,y)],c,5); T(90+i*240,y+5,l,sz=14)
T(1000,y+5,"Illustration hai, scale mein nahi. Poori wiring: rc-car-wiring-diagram.png",sz=13,c="#64748b")

svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial, sans-serif"><rect width="100%" height="100%" fill="#ffffff"/>'+"".join(o)+'</svg>'
open("../../docs/images/rc-car-parts-layout.svg","w").write(svg)
cairosvg.svg2png(bytestring=svg.encode(),write_to="../../docs/images/rc-car-parts-layout.png",output_width=W*2,output_height=H*2)
print("ok")
