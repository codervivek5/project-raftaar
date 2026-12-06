import cairosvg
W,H=2000,1290
o=[]
def R(x,y,w,h,f,s="#1f2937",rx=6,sw=2,dash=None,op=1):
    d=f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{s}" stroke-width="{sw}" opacity="{op}"{d}/>')
def T(x,y,s,a="start",sz=13,c="#0f172a",b=False,rot=None):
    r=f' transform="rotate({rot} {x} {y})"' if rot is not None else ""
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{sz}" fill="{c}"{" font-weight=\"700\"" if b else ""}{r}>{s}</text>')
def C(x,y,r,f,s="none",sw=0): o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>')
def wire(p1,p2,c,bend=0,w=4):
    (x1,y1),(x2,y2)=p1,p2
    mx,my=(x1+x2)/2,(y1+y2)/2
    o.append(f'<path d="M{x1},{y1} Q{mx+bend},{my-abs(bend)*0.0} {x2},{y2}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>')
    C(x1,y1,4,c); C(x2,y2,4,c)
def wirep(pts,c,w=4):
    o.append(f'<polyline points="{" ".join(f"{x},{y}" for x,y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>')
    C(*pts[0],4,c); C(*pts[-1],4,c)

T(W/2,40,"Breadboard Circuit – ESP32 + TB6612FNG + MP1584 (bench test, Stage 3)","middle",24,b=True)
T(W/2,64,"Breadboard par motors ko ESP32 se chalakar test karne ka layout. Optional parts baad mein jodein.","middle",14,"#475569")

# breadboard geometry
P=24; BX=160; BY=360; N=63
def cx(c): return BX+40+(c-1)*P
rows={}
yy=BY+70
for i,r in enumerate("abcde"): rows[r]=yy+i*P
yy=rows["e"]+3*P
for i,r in enumerate("fghij"): rows[r]=yy+i*P
railT={"+":BY+20,"-":BY+38}; railB={"+":rows["j"]+40,"-":rows["j"]+58}
def h(c,r): return (cx(c),rows[r])
BW=40+(N-1)*P+40; BH=railB["-"]-BY+22
R(BX,BY,BW,BH,"#f5f5f4","#a8a29e",rx=10,sw=2)
R(BX+10,rows["e"]+P*0.8,BW-20,P*1.4,"#e7e5e4","none",rx=3,sw=0)
for rail,nm in ((railT,"top"),(railB,"bot")):
    o.append(f'<line x1="{BX+20}" y1="{rail["+"]-11}" x2="{BX+BW-20}" y2="{rail["+"]-11}" stroke="#dc2626" stroke-width="2"/>') if nm=="top" else None
    o.append(f'<line x1="{BX+20}" y1="{rail["-"]+11}" x2="{BX+BW-20}" y2="{rail["-"]+11}" stroke="#2563eb" stroke-width="2"/>') if nm=="bot" else None
    for c in range(1,N+1):
        if (c-1)%6==5: continue
        for k in "+-": R(cx(c)-4,rail[k]-4,8,8,"#57534e","none",rx=1,sw=0)
    T(BX+12,rail["+"]+5,"+","middle",14,"#dc2626",True); T(BX+12,rail["-"]+5,"−","middle",14,"#2563eb",True)
    T(BX+BW-12,rail["+"]+5,"+","middle",14,"#dc2626",True); T(BX+BW-12,rail["-"]+5,"−","middle",14,"#2563eb",True)
o.append(f'<line x1="{BX+20}" y1="{railB["+"]-11}" x2="{BX+BW-20}" y2="{railB["+"]-11}" stroke="#dc2626" stroke-width="2"/>')
o.append(f'<line x1="{BX+20}" y1="{railT["-"]+11}" x2="{BX+BW-20}" y2="{railT["-"]+11}" stroke="#2563eb" stroke-width="2"/>')
for r,y in rows.items():
    T(BX+18,y+4,r,"middle",10,"#78716c"); T(BX+BW-18,y+4,r,"middle",10,"#78716c")
    for c in range(1,N+1): R(cx(c)-4,y-4,8,8,"#57534e","none",rx=1,sw=0)
for c in (1,5,10,15,20,25,30,35,40,45,50,55,60):
    T(cx(c),rows["a"]-12,str(c),"middle",9,"#78716c"); T(cx(c),rows["j"]+22,str(c),"middle",9,"#78716c")
# rail labels
T(BX+BW+8,railT["+"]+5,"5 V rail (buck OUT+)",sz=12,c="#ea580c",b=True)
T(BX+BW+8,railT["-"]+5,"GND rail",sz=12,c="#111",b=True)
T(BX+BW+8,railB["+"]+5,"7.4 V rail (battery +)",sz=12,c="#dc2626",b=True)
T(BX+BW+8,railB["-"]+5,"GND rail",sz=12,c="#111",b=True)

# --- MP1584 buck: OUT pins row c, IN pins row h, cols 5 & 10
x1,x2=cx(5),cx(10)
R(x1-14,rows["c"]-14,x2-x1+28,rows["h"]-rows["c"]+28,"#1d4ed8","#1e3a8a",rx=4,op=.93)
C((x1+x2)/2+12,(rows["c"]+rows["h"])/2-18,9,"#f59e0b","#78350f",1)
T((x1+x2)/2,(rows["c"]+rows["h"])/2+8,"MP1584","middle",13,"#fff",True)
T((x1+x2)/2,(rows["c"]+rows["h"])/2+24,"5.0 V set","middle",11,"#bfdbfe")
for (c,r,l) in [(5,"c","OUT+"),(10,"c","OUT−"),(5,"h","IN+"),(10,"h","IN−")]:
    C(*h(c,r),5,"#fbbf24","#78350f",1)
    T(cx(c),rows[r]+(-20 if r=="c" else 26),l,"middle",11,"#1e3a8a",True)

# --- TB6612 cols 30-37, top pins row d, bottom row h
tx1,tx2=cx(30),cx(37)
R(tx1-14,rows["d"]-14,tx2-tx1+28,rows["h"]-rows["d"]+28,"#b91c1c","#7f1d1d",rx=4,op=.93)
R((tx1+tx2)/2-20,(rows["d"]+rows["h"])/2-22,40,24,"#111",rx=2)
T((tx1+tx2)/2,(rows["d"]+rows["h"])/2+18,"TB6612FNG","middle",12,"#fff",True)
top=["PWMA","AIN2","AIN1","STBY","BIN1","BIN2","PWMB","GND"]
bot=["VM","VCC","GND","AO1","AO2","BO2","BO1","GND"]
for i,(a,b_) in enumerate(zip(top,bot)):
    c=30+i
    C(*h(c,"d"),5,"#fbbf24","#78350f",1); C(*h(c,"h"),5,"#fbbf24","#78350f",1)
    T(cx(c)+4,rows["d"]+10,a,"end",10,"#fff",True,rot=-90)
    T(cx(c)+4,rows["h"]-10,b_,"start",10,"#fff",True,rot=-90)

# --- ESP32 above board, horizontal, USB at left; bottom-edge pins over cols 22..36
EY=130
pinsB=["VIN","GND","D13","D12","D14","D27","D26","D25","D33","D32","D35","D34","VN","VP","EN"]
pinsT=["3V3","GND","D15","D2","D4","RX2","TX2","D5","D18","D19","D21","RX0","TX0","D22","D23"]
ex1=cx(22)-30; ex2=cx(36)+30
R(ex1,EY,ex2-ex1,160,"#1e293b","#0f172a",rx=8)
R(ex1-22,EY+63,30,34,"#d1d5db",rx=3,s="#475569",sw=1)
T(ex1-30,EY+85,"USB","end",11,"#475569",True)
R(cx(27),EY+58,cx(33)-cx(27),44,"#94a3b8",rx=3,s="#475569"); T((cx(27)+cx(33))/2,EY+85,"ESP32-WROOM","middle",12,"#0f172a",True)
for i,(pb,pt) in enumerate(zip(pinsB,pinsT)):
    c=22+i
    C(cx(c),EY+150,5,"#fbbf24","#78350f",1); T(cx(c)+4,EY+140,pb,"start",11,"#fff",True,rot=-90)
    C(cx(c),EY+10,5,"#fbbf24","#78350f",1); T(cx(c)+4,EY+20,pt,"end",11,"#cbd5e1",False,rot=-90)
T((ex1+ex2)/2,EY-24,"ESP32 DevKit V1 (30-pin) – breadboard ke bahar, male-female jumper wires se","middle",13,"#0f172a",True)
def ep(c): return (cx(c),EY+150)

# --- wires
RED="#dc2626";ORG="#ea580c";BLK="#111";PUR="#9333ea"
# buck OUT+ -> top 5V rail, OUT- -> top GND rail
wirep([h(5,"a"),(cx(5),railT["+"])],ORG)
wirep([h(10,"a"),(cx(10),railT["-"])],BLK)
# buck IN+ -> bottom 7.4V rail, IN- -> bottom GND
wirep([h(5,"j"),(cx(5),railB["+"])],RED)
wirep([h(10,"j"),(cx(10),railB["-"])],BLK)
# ESP32 VIN <- 5V rail, GND <- GND rail
wirep([ep(22),(cx(22),railT["+"])],ORG)
wirep([ep(23),(cx(23),railT["-"])],BLK)
# ESP32 3V3 (top edge col22) -> TB VCC (col31 row i): route around left
wirep([(cx(22),EY+10),(cx(22),EY-14),(BX-40,EY-14),(BX-40,railB["-"]+40),(cx(31),railB["-"]+40),(cx(31),rows["j"])],PUR)
T(BX-46,(EY+railB["-"])/2,"3V3 → TB6612 VCC","middle",12,PUR,True,rot=-90)
# signals
sig=[("D25",29,30,"a","#2563eb"),("D26",28,32,"b","#0891b2"),("D27",27,31,"c","#7c3aed"),
     ("D13",24,33,"a","#16a34a"),("D33",30,34,"b","#db2777"),("D32",31,35,"c","#ca8a04"),("D14",26,36,"a","#0d9488")]
for nm,ec,tc,r,col in sig:
    x1_,y1_=ep(ec); x2_,y2_=h(tc,r)
    o.append(f'<path d="M{x1_},{y1_} C{x1_},{y1_+40} {x2_},{y2_-50} {x2_},{y2_}" fill="none" stroke="{col}" stroke-width="3.5" stroke-linecap="round"/>')
    C(x1_,y1_,4,col); C(x2_,y2_,4,col)
# TB GND top (col37) -> top GND rail
wirep([h(37,"b"),(cx(37)+0,railT["-"])],BLK)
# TB VM (col30 j) -> bottom 7.4V rail ; GND col32 j -> bottom GND ; GND col37 j -> bottom GND
wirep([h(30,"j"),(cx(30),railB["+"])],RED)
wirep([h(32,"j"),(cx(32),railB["-"])],BLK)
wirep([h(37,"j"),(cx(37),railB["-"])],BLK)
# GND rails bridge (right end) top - to bottom -
wirep([(cx(62),railT["-"]),(cx(62)+30,railT["-"]),(cx(62)+30,railB["-"]),(cx(62),railB["-"])],BLK)
T(cx(62)+36,(railT["-"]+railB["-"])/2,"GND jodna","start",11,"#111",True)

# divider: R1 bottom + rail col51 -> col52 j ; R2 col52 g -> col56 g ; col56 i -> GND rail col57
def resistor(p1,p2,label):
    (x1_,y1_),(x2_,y2_)=p1,p2
    o.append(f'<line x1="{x1_}" y1="{y1_}" x2="{x2_}" y2="{y2_}" stroke="#9ca3af" stroke-width="2.5"/>')
    mx,my=(x1_+x2_)/2,(y1_+y2_)/2
    import math
    ang=math.degrees(math.atan2(y2_-y1_,x2_-x1_))
    o.append(f'<g transform="translate({mx},{my}) rotate({ang})"><rect x="-16" y="-6" width="32" height="12" rx="5" fill="#e7c9a0" stroke="#92400e"/><rect x="-9" y="-6" width="3" height="12" fill="#a16207"/><rect x="-2" y="-6" width="3" height="12" fill="#111"/><rect x="5" y="-6" width="3" height="12" fill="#ca8a04"/></g>')
    C(x1_,y1_,3.5,"#6b7280"); C(x2_,y2_,3.5,"#6b7280")
    T(mx+(0),my+(-14 if y1_==y2_ else 0)+ (0),label,"middle",11,"#0f172a",True)
resistor((cx(51),railB["+"]),h(52,"j"),"")
T(cx(51)-10,rows["i"]+4,"R1 100k","end",11,"#0f172a",True)
resistor(h(52,"g"),h(56,"g"),"")
T(cx(54),rows["h"]+5,"R2 47k","middle",11,"#0f172a",True)
wirep([h(56,"j"),(cx(57),railB["-"])],BLK)
# GPIO34 jumper from col52 f to ESP32 D34 (col33)
x1_,y1_=ep(33); x2_,y2_=h(52,"f")
o.append(f'<path d="M{x1_},{y1_} C{x1_+260},{y1_+20} {x2_+20},{y2_-260} {x2_},{y2_}" fill="none" stroke="#f97316" stroke-width="3.5" stroke-linecap="round"/>')
C(x1_,y1_,4,"#f97316"); C(x2_,y2_,4,"#f97316")
T(cx(53),rows["c"],"ESP32 GPIO34 (battery level)",sz=12,c="#c2410c",b=True)

# motors below
MY=railB["-"]+90
def motor(x,label,ca,cb,la):
    R(x,MY,150,80,"#a3a3a3",rx=12); C(x+40,MY+40,24,"#d4d4d4","#525252",2); T(x+40,MY+46,"M","middle",18,"#1f2937",True)
    T(x+100,MY+36,label.split("|")[0],"middle",13,"#111",True); T(x+100,MY+54,label.split("|")[1],"middle",11,"#334155")
    for c,dx in ((ca,60),(cb,90)):
        o.append(f'<path d="M{cx(c)},{rows["i"]} C{cx(c)},{MY-40} {x+dx},{MY-40} {x+dx},{MY}" fill="none" stroke="#6b7280" stroke-width="3.5"/>')
        C(cx(c),rows["i"],4,"#6b7280")
    T(x+75,MY+100,la,"middle",11,"#475569")
motor(cx(24),"Drive|motor",33,34,"AO1 (col 33) + AO2 (col 34)")
motor(cx(38),"Steering|motor",36,35,"BO1 (col 36) + BO2 (col 35)")
# battery pack
R(BX,MY,330,80,"#fff7ed","#ea580c",rx=10)
T(BX+165,MY+28,"Battery: 2×18650 → BMS → switch","middle",13,"#111",True)
T(BX+165,MY+48,"7.4–8.4 V","middle",12,"#475569")
wirep([(BX+60,MY),(BX+60,MY-30),(cx(2),MY-30),(cx(2),railB["+"])],RED)
wirep([(BX+110,MY),(BX+110,MY-20),(cx(3),MY-20),(cx(3),railB["-"])],BLK)
T(BX+165,MY+68,"P+ → 7.4 V rail, P− → GND rail","middle",11,"#b91c1c")

# --- inset: how breadboard is connected inside
IX,IY=1420,800
R(IX,IY,380,460,"#ffffff","#334155",rx=10)
T(IX+190,IY+26,"Breadboard andar se kaise jude hain","middle",14,"#0f172a",True)
ix=lambda k: IX+60+k*36
iy0=IY+60
# rails
for j,(col,lab) in enumerate((("#dc2626","+"),("#2563eb","−"))):
    y=iy0+j*24
    o.append(f'<rect x="{IX+40}" y="{y-8}" width="{250}" height="16" rx="8" fill="{col}" opacity=".18"/>')
    for k in range(7): C(ix(k),y,4,"#57534e")
    T(IX+28,y+5,lab,"middle",14,col,True)
# terminal strips
ya=[iy0+70+i*22 for i in range(5)]; yf=[ya[-1]+50+i*22 for i in range(5)]
for k in range(7):
    o.append(f'<rect x="{ix(k)-9}" y="{ya[0]-10}" width="18" height="{ya[-1]-ya[0]+20}" rx="9" fill="#16a34a" opacity=".22"/>')
    o.append(f'<rect x="{ix(k)-9}" y="{yf[0]-10}" width="18" height="{yf[-1]-yf[0]+20}" rx="9" fill="#16a34a" opacity=".22"/>')
    for y in ya+yf: C(ix(k),y,4,"#57534e")
for r,y in zip("abcde",ya): T(IX+40,y+4,r,"middle",10,"#78716c")
for r,y in zip("fghij",yf): T(IX+40,y+4,r,"middle",10,"#78716c")
o.append(f'<rect x="{IX+48}" y="{ya[-1]+16}" width="{240}" height="18" fill="#e7e5e4"/>')
T(IX+168,ya[-1]+30,"beech ki khai (gap) – dono side alag","middle",10,"#57534e")
by=yf[-1]+30
T(IX+16,by,"• Lal/neeli rail: poori line ek saath judi",sz=11)
T(IX+16,by+17,"  (kuch boards mein rail beech se kati hoti hai)",sz=10,c="#64748b")
T(IX+16,by+34,"• Hara column: a–e ke 5 hole jude, f–j ke 5 jude",sz=11)
T(IX+16,by+51,"• Ek module ke do pin ek hi column mein na lagayein",sz=11)

# notes
NY=MY+140
notes=["Pin naam apne TB6612 module par likhe labels se milayein; kuch clones mein order alag hota hai.",
       "Buck ka output pehle multimeter se 5.0 V set karein, phir ESP32 ka VIN jodein. Test karte waqt ESP32 USB se bhi chal sakta hai.",
       "TB6612 ki VCC sirf 3.3 V (ESP32 ka 3V3 pin). VM battery ke 7.4 V se. Sab GND ek saath (dono GND rails jodein).",
       "Motor ka current 1.2 A se zyada ho to breadboard ki patli strips garam ho sakti hain; tab motor wires seedhe module par solder karein."]
for i,n in enumerate(notes): T(BX,NY+i*20,"• "+n,sz=12,c="#334155")

svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial, sans-serif"><rect width="100%" height="100%" fill="#ffffff"/>'+"".join(o)+'</svg>'
open("../../docs/images/rc-car-breadboard-circuit.svg","w").write(svg)
cairosvg.svg2png(bytestring=svg.encode(),write_to="../../docs/images/rc-car-breadboard-circuit.png",output_width=W*2,output_height=H*2)
print("ok", MY, NY)
