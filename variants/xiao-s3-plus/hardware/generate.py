#!/usr/bin/env python3
"""Regenerate KiCad 10 project using pcbnew and deterministic grid router."""
import pcbnew as p, numpy as np, math, heapq, uuid, csv, json, re
from pathlib import Path
from collections import defaultdict
HERE=Path(__file__).resolve().parent
NAME="Paky76_Smart_Relay"
ROOT=Path("/usr/share/kicad")
G=.254; OX=50.8; OY=50.8; W=260; H=200
uid=lambda s:str(uuid.uuid5(uuid.NAMESPACE_URL,"paky76-relay-v13-xiao/"+s))
rootid=uid("root")
def mm(v):return p.FromMM(v)
def pos(x,y):return p.VECTOR2I(mm(OX+x),mm(OY+y))
def xy(v):return (p.ToMM(v.x)-OX,p.ToMM(v.y)-OY)
def grid(v):return tuple(round(c/G) for c in xy(v))
def vgrid(q):return pos(q[0]*G,q[1]*G)
def fp(l,n):return l+":"+n
HDR="Connector_PinHeader_2.54mm"; SOCKET="Connector_PinSocket_2.54mm"
RES=fp("Resistor_THT","R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal")
# initial placement (mm relative to lower-left drawing origin, top view)
parts=[]
def add(ref,val,foot,sym,x,y,pins,sx,sy,rot=0):
    parts.append(dict(ref=ref,val=val,foot=foot,sym=sym,x=x,y=y,pins=pins,sx=sx,sy=sy,rot=rot))
def ns(*a):return {str(i+1):v for i,v in enumerate(a)}
add("J1","5V DC INPUT",fp("TerminalBlock_Phoenix","TerminalBlock_Phoenix_MKDS-1,5-2-5.08_1x02_P5.08mm_Horizontal"),"Connector_Generic:Conn_01x02",12.7,7.62,ns("VIN","GND"),43.18,30.48)
add("F1","PTC 1.1A",fp("Fuse","Fuse_1812_4532Metric"),"Device:Polyfuse",25.4,8.89,ns("VIN","V5"),83.82,30.48)
add("C1","470uF / 10V",fp("Capacitor_THT","CP_Radial_D8.0mm_P2.50mm"),"Device:C_Polarized",10.16,19.05,ns("V5","GND"),119.38,30.48)
add("C2","100nF / 50V",fp("Capacitor_THT","C_Disc_D5.0mm_W2.5mm_P2.50mm"),"Device:C",22.86,16.51,ns("V5","GND"),152.4,30.48)
add("JP1","ESP POWER",fp(HDR,"PinHeader_1x02_P2.54mm_Vertical"),"Connector_Generic:Conn_01x02",27.94,21.59,ns("V5","ESP_5V"),187.96,30.48)
add("J2","XIAO LEFT D0-D6",fp(SOCKET,"PinSocket_1x07_P2.54mm_Vertical"),"Connector_Generic:Conn_01x07",10.16,27.94,ns("GPIO1","GPIO2",None,"GPIO4","GPIO5",None,None),43.18,76.2)
add("J3","XIAO RIGHT 5V-D7",fp(SOCKET,"PinSocket_1x07_P2.54mm_Vertical"),"Connector_Generic:Conn_01x07",25.4,27.94,ns("ESP_5V","GND",None,None,None,None,None),91.44,76.2)
add("J4","RELAY CW-022",fp(HDR,"PinHeader_1x06_P2.54mm_Vertical"),"Connector_Generic:Conn_01x06",60.96,17.78,ns("GND","IN1","IN2","IN3","IN4","V5"),187.96,76.2)
for i,gpio in enumerate([1,2,4,5],1):
    y=8.89+(i-1)*10.16
    sx=38.1+(i-1)*59.69
    add(f"R{i}", "1k", RES,"Device:R",33.02,y,ns(f"GPIO{gpio}",f"B{i}"),sx,125.73)
    add(f"R{i+4}","10k",RES,"Device:R",33.02,y+3.81,ns(f"B{i}","GND"),sx,151.13)
    add(f"Q{i}","2N3904",fp("Package_TO_SOT_THT","TO-92_Inline_Wide"),"Transistor_BJT:Q_NPN_EBC",46.99,y+1.27,ns("GND",f"B{i}",f"IN{i}"),sx+25.4,133.35)
for i,(x,y) in enumerate([(3.81,3.81),(62.23,3.81),(3.81,46.99),(62.23,46.99)],1):
    add(f"H{i}","M3",fp("MountingHole","MountingHole_3.2mm_M3"),"Mechanical:MountingHole",x,y,{},245.11,30.48+(i-1)*10.16)
# Extract complete top-level symbol from KiCad library (not an inherited symbol).
def symbol_raw(lib,name):
    t=(ROOT/"symbols"/(lib+".kicad_sym")).read_text()
    m=re.search(r'^\s*\(symbol "'+re.escape(name)+r'"\s*$',t,re.M)
    if not m:raise RuntimeError(name)
    start=t.index("(",m.start());depth=0;quoted=False;esc=False
    for j in range(start,len(t)):
        c=t[j]
        if quoted:
            if esc:esc=False
            elif c=="\\":esc=True
            elif c=='"':quoted=False
        elif c=='"':quoted=True
        elif c=='(':depth+=1
        elif c==')':
            depth-=1
            if depth==0:return t[start:j+1]
    raise RuntimeError("unterminated")
# Simple S-expression parser, used only to obtain symbol pin geometry.
def parse(s):
    tok=re.findall(r'"(?:\\.|[^"\\])*"|[()]|[^\s()]+',s)
    stack=[];obj=None
    for t in tok:
        if t=="(":stack.append([])
        elif t==")":
            obj=stack.pop()
            if stack:stack[-1].append(obj)
        else: stack[-1].append(json.loads(t) if t.startswith('"') else t)
    return obj
def nodes(e,k):return [a for a in e if isinstance(a,list) and a and a[0]==k]
def child(e,k):return nodes(e,k)[0]
def q(s):return json.dumps(str(s),ensure_ascii=False)
libs={}
for d in parts:
    lib,name=d["sym"].split(":")
    if d["sym"] not in libs:
        raw=symbol_raw(lib,name); ast=parse(raw)
        pinmap={}
        for sub in nodes(ast,"symbol"):
            for pin in nodes(sub,"pin"):
                no=child(pin,"number")[1]; at=child(pin,"at")
                pinmap[no]=(float(at[1]),float(at[2]),int(at[3]))
        libs[d["sym"]]=(raw.replace('(symbol "'+name+'"','(symbol "'+d["sym"]+'"',1),pinmap)
# modern schema with net labels and explicit NCs
sch=[f'(kicad_sch (version 20250114) (generator eeschema) (uuid "{rootid}") (paper "A4") (title_block (title "PAKY76 Smart Relay") (rev "1.3") (comment 1 "5 V DC only - prototype"))',
     '(lib_symbols '+ '\n'.join(raw for raw,_ in libs.values())+')']
def prop(k,v,x,y,hide=False):
    return f'(property {q(k)} {q(v)} (at {x:.3f} {y:.3f} 0) (effects (font (size 1.1 1.1)) {"(hide yes)" if hide else ""}))'
def note(t,x,y,size=2):
    sch.append(f'(text {q(t)} (at {x} {y} 0) (effects (font (size {size} {size})) (justify left)) (uuid "{uid(t)}"))')
note("PAKY76 SMART RELAY / 5 V DC",25,16.51,2.7)
note("ALIMENTAZIONE E JUMPER ESP",25,22.86)
note("XIAO ESP32-S3 Plus - USB verso pin 1",25,55.88)
note("USCITA MODULO RELE 5 V ACTIVE LOW",160.02,55.88)
note("QUATTRO DRIVER OPEN COLLECTOR / HIGH = ON",25,106.68)
note("J2/J3 sono socket del modulo; J4 va al CW-022 con cavo 1:1 solo dopo verifica pinout.",25,180.34,1.15)
note("Solo SELV 5 V. Non collegare rete AC. Aprire JP1 e scollegare alimentazione esterna durante USB.",25,186.69,1.15)
for d in parts:
    ref=d["ref"]; sx,sy=d["sx"],d["sy"]; pins=libs[d["sym"]][1]
    # standard symbols: connector fields to right, resistors and transistors to right.
    px=sx+9 if d["sym"].startswith("Connector") else sx+7.62
    py=sy-4.0
    sch.append(f'(symbol (lib_id {q(d["sym"])}) (at {sx} {sy} 0) (unit 1) (in_bom {"no" if ref.startswith("H") else "yes"}) (on_board yes) (dnp no) (uuid "{uid(ref)}") '+prop("Reference",ref,px,py)+prop("Value",d["val"],px,py+2.54)+prop("Footprint",d["foot"],sx,sy,True)+prop("Datasheet","",sx,sy,True)+''.join(f'(pin {q(n)} (uuid "{uid(ref+"pin"+n)}"))' for n in pins)+f'(instances (project "{NAME}" (path "/{rootid}" (reference "{ref}") (unit 1)))))')
    for num,(lx,ly,ang) in pins.items():
        x,y=sx+lx,sy-ly
        net=d["pins"].get(num)
        if net is None:
            sch.append(f'(no_connect (at {x:.3f} {y:.3f}) (uuid "{uid(ref+num+"nc")}"))')
            continue
        # wire outward from pin and place horizontal label at far end
        dx,dy={0:(-5.08,0),180:(5.08,0),90:(0,5.08),270:(0,-5.08)}[ang]
        ex,ey=x+dx,y+dy
        sch.append(f'(wire (pts (xy {x:.3f} {y:.3f}) (xy {ex:.3f} {ey:.3f})) (stroke (width 0) (type default)) (uuid "{uid(ref+num+"wire")}"))')
        # labels need point at far endpoint; orientation mainly left/right.
        angle=180 if dx<0 else 0
        just="right bottom" if dx<0 else "left bottom"
        sch.append(f'(label {q(net)} (at {ex:.3f} {ey:.3f} {angle}) (effects (font (size 1 1)) (justify {just})) (uuid "{uid(ref+num+"label")}"))')
sch.append(")")
(HERE/(NAME+".kicad_sch")).write_text("\n".join(sch))
# Board
b=p.BOARD(); b.SetCopperLayerCount(2)
b.GetDesignSettings().m_MinClearance=mm(.20)
b.GetDesignSettings().m_CopperEdgeClearance=mm(.30)
netnames=sorted({n for d in parts for n in d["pins"].values() if n})
nets={}
for n in netnames:
    o=p.NETINFO_ITEM(b,"/"+n);b.Add(o);nets[n]=o
for d in parts:
    for pin,n in d["pins"].items():
        if n is None:
            nn=f"unconnected-({d['ref']}-Pin_{pin}-Pad{pin})"
            o=p.NETINFO_ITEM(b,nn);b.Add(o);nets[nn]=o
groups=defaultdict(list);padobs=[]
def footprint(d):
    lib,n=d["foot"].split(":")
    f=p.FootprintLoad(str(ROOT/"footprints"/(lib+".pretty")),n)
    assert f,d["foot"]
    f.SetReference(d["ref"]);f.SetValue(d["val"]);f.SetFPID(p.LIB_ID(lib,n));f.SetOrientationDegrees(d["rot"]);f.SetPosition(pos(d["x"],d["y"]))
    path=p.KIID_PATH();path.append(p.KIID(rootid));path.append(p.KIID(uid(d["ref"])));f.SetPath(path)
    f.Value().SetVisible(False)
    f.Reference().SetTextSize(p.VECTOR2I(mm(.85),mm(.85)));f.Reference().SetTextThickness(mm(.14))
    if d["ref"].startswith("H"):f.Reference().SetVisible(False)
    if d["ref"] in ("R5","R6","R7","R8"):
        f.Reference().SetPosition(pos(d["x"]-2.0,d["y"]))
    b.Add(f)
    for pad in f.Pads():
        n=d["pins"].get(pad.GetNumber())
        if n:pad.SetNet(nets[n]);groups[n].append((grid(pad.GetPosition()),pad.GetPosition(),pad.IsOnLayer(p.F_Cu),pad.IsOnLayer(p.B_Cu)))
        if n is None and pad.GetNumber() in d["pins"]:
            pad.SetNet(nets[f"unconnected-({d['ref']}-Pin_{pad.GetNumber()}-Pad{pad.GetNumber()})"])
        xx,yy=xy(pad.GetPosition());size=pad.GetSize()
        # all placements 0 degrees
        padobs.append((xx/G,yy/G,p.ToMM(size.x)/G/2,p.ToMM(size.y)/G/2,n,pad.IsOnLayer(p.F_Cu),pad.IsOnLayer(p.B_Cu)))
    return f
for d in parts:footprint(d)
def line(a,c,layer=p.Edge_Cuts,width=.05):
    s=p.PCB_SHAPE(b);s.SetShape(p.SHAPE_T_SEGMENT);s.SetStart(pos(*a));s.SetEnd(pos(*c));s.SetLayer(layer);s.SetWidth(mm(width));b.Add(s)
for a,c in zip([(0,0),(W*G,0),(W*G,H*G),(0,H*G)],[(W*G,0),(W*G,H*G),(0,H*G),(0,0)]):line(a,c)
def silk(t,x,y,size=1,angle=0):
    s=p.PCB_TEXT(b);s.SetText(t);s.SetPosition(pos(x,y));s.SetTextSize(p.VECTOR2I(mm(size),mm(size)));s.SetTextThickness(mm(.15));s.SetLayer(p.F_SilkS);s.SetTextAngle(p.EDA_ANGLE(angle,p.DEGREES_T));b.Add(s)
silk("PAKY76 SMART RELAY",39.37,3.1,1.35);silk("REV 1.3 | 5V DC ONLY",39.37,5.2,.95)
silk("+5V    GND",15.24,4.2,.85);silk("USB",17.78,25.0,.95);silk("XIAO S3+",17.78,36.0,1.1);silk("D6 / D7",17.78,48.65,.85)

for i,t in enumerate(["GND","IN1","IN2","IN3","IN4","+5V"]):silk(t,57.4,17.78+i*2.54,.8)
# deterministic two-layer grid autorouter. Obstacles inflated by routing clearance.
tracks=[];vias=[]
def paint(arr,cx,cy,rx,ry):
    x0=max(0,math.floor(cx-rx));x1=min(W,math.ceil(cx+rx));y0=max(0,math.floor(cy-ry));y1=min(H,math.ceil(cy+ry))
    arr[y0:y1+1,x0:x1+1]=True
def disk(arr,cx,cy,r):
    x0=max(0,math.floor(cx-r));x1=min(W,math.ceil(cx+r));y0=max(0,math.floor(cy-r));y1=min(H,math.ceil(cy+r))
    yy,xx=np.ogrid[y0:y1+1,x0:x1+1];arr[y0:y1+1,x0:x1+1]|=((xx-cx)**2+(yy-cy)**2<=r*r)
def stroke(arr,a,c,r):
    n=max(abs(a[0]-c[0]),abs(a[1]-c[1]),1)
    for i in range(n+1):disk(arr,a[0]+(c[0]-a[0])*i/n,a[1]+(c[1]-a[1])*i/n,r)
def blocks(net,width,via_d):
    blocked=np.zeros((2,H+1,W+1),bool); via=np.zeros((H+1,W+1),bool)
    margin=(width/2+.24+.13)/G; vm=(via_d/2+.24+.13)/G
    edge=math.ceil((.4+width/2)/G)
    blocked[:,:edge,:]=True;blocked[:,-edge:,:]=True;blocked[:,:,:edge]=True;blocked[:,:,-edge:]=True
    via[:edge+2,:]=True;via[-edge-2:,:]=True;via[:,:edge+2]=True;via[:,-edge-2:]=True
    # route no copper in lower antenna area under module, beyond last pin row.
    blocked[:,187:,20:125]=True;via[185:,18:127]=True
    for x,y,rx,ry,n,F,B in padobs:
        paint(via,x,y,rx+vm,ry+vm)
        if n==net:continue
        for l,exist in enumerate([F,B]):
            if exist:paint(blocked[l],x,y,rx+margin,ry+margin)
    for n,l,a,c,w in tracks:
        if n==net:continue
        stroke(blocked[l],a,c,(w/2+width/2+.24+.13)/G)
        stroke(via,a,c,(w/2+via_d/2+.24+.13)/G)
    for n,a,d in vias:
        disk(via,*a,(d/2+via_d/2+.24+.13)/G)
        if n==net:continue
        for l in range(2):disk(blocked[l],*a,(d/2+width/2+.24+.13)/G)
    return blocked,via
MOV=[(1,0,10),(-1,0,10),(0,1,10),(0,-1,10),(1,1,14),(-1,1,14),(1,-1,14),(-1,-1,14)]
def search(net,start,end,width,vd):
    blocked,forbidvia=blocks(net,width,vd)
    s,_,sf,sb=start;t,_,tf,tb=end
    starts=[(s[0],s[1],l) for l,ok in enumerate([sf,sb]) if ok]
    goals={(t[0],t[1],l) for l,ok in enumerate([tf,tb]) if ok}
    for x,y,l in starts+list(goals):blocked[l,y,x]=False
    def h(x,y):
        dx,dy=abs(x-t[0]),abs(y-t[1]);return 10*max(dx,dy)+4*min(dx,dy)
    heap=[];dist={};prev={}
    for st in starts:dist[st]=0;heapq.heappush(heap,(h(*st[:2]),0,st))
    while heap:
        _,cost,cur=heapq.heappop(heap)
        if cost!=dist[cur]:continue
        if cur in goals:
            path=[cur]
            while cur in prev:cur=prev[cur];path.append(cur)
            return path[::-1]
        x,y,l=cur
        for dx,dy,c in MOV:
            xx,yy=x+dx,y+dy
            if not(0<=xx<=W and 0<=yy<=H) or blocked[l,yy,xx]:continue
            if dx and dy and (blocked[l,y,xx] or blocked[l,yy,x]):continue
            nxt=(xx,yy,l);nc=cost+c
            if nc<dist.get(nxt,1e9):dist[nxt]=nc;prev[nxt]=cur;heapq.heappush(heap,(nc+h(xx,yy),nc,nxt))
        if not forbidvia[y,x] and not blocked[1-l,y,x]:
            nxt=(x,y,1-l);nc=cost+100
            if nc<dist.get(nxt,1e9):dist[nxt]=nc;prev[nxt]=cur;heapq.heappush(heap,(nc+h(x,y),nc,nxt))
    return None
def segment(net,l,a,c,width,exacta=None,exactc=None):
    if a==c and exacta==exactc:return
    t=p.PCB_TRACK(b);t.SetStart(exacta if exacta is not None else vgrid(a));t.SetEnd(exactc if exactc is not None else vgrid(c));t.SetWidth(mm(width));t.SetLayer([p.F_Cu,p.B_Cu][l]);t.SetNet(nets[net])
    if t.GetStart()!=t.GetEnd():b.Add(t);tracks.append((net,l,a,c,width))
def route(net,start,end,width):
    vd=1.0 if width>=.8 else .8
    path=search(net,start,end,width,vd)
    if not path:raise RuntimeError("Route failed "+net+" "+str((start,end)))
    # compress collinear paths, preserve exact pad coordinates
    linepts=[path[0]]
    for i in range(1,len(path)-1):
        a,c,d=path[i-1:i+2]
        if (c[0]-a[0],c[1]-a[1],c[2]-a[2])!=(d[0]-c[0],d[1]-c[1],d[2]-c[2]):linepts.append(c)
    linepts.append(path[-1])
    for i,(a,c) in enumerate(zip(linepts,linepts[1:])):
        if a[2]!=c[2]:
            via=p.PCB_VIA(b);via.SetPosition(vgrid(a));via.SetWidth(mm(vd));via.SetDrill(mm(.5 if vd==1.0 else .4));via.SetViaType(p.VIATYPE_THROUGH);via.SetNet(nets[net]);b.Add(via);vias.append((net,a[:2],vd))
        else:
            segment(net,a[2],a[:2],c[:2],width,start[1] if i==0 else None,end[1] if i==len(linepts)-2 else None)
order=["VIN","V5","ESP_5V","GND"]+[f"B{i}" for i in range(1,5)]+["GPIO1","GPIO2","GPIO4","GPIO5"]+[f"IN{i}" for i in range(1,5)]
for n in order:
    pts=groups[n];linked=[pts[0]];rest=pts[1:]
    while rest:
        a,c=min(((a,c) for a in linked for c in rest),key=lambda ac: sum((x-y)**2 for x,y in zip(ac[0][0],ac[1][0])))
        route(n,a,c,.85 if n in ("VIN","V5","ESP_5V","GND") else .33)
        linked.append(c);rest.remove(c)
    print("routed",n,len(pts),flush=True)
p.SaveBoard(str(HERE/(NAME+".kicad_pcb")),b)
# machine-readable footprint and expected net list, BOM
with (HERE/"netmap.csv").open("w") as f:
    w=csv.writer(f,lineterminator="\n");w.writerow(["reference","pin","net"])
    for d in parts:
        for pin,n in d["pins"].items():w.writerow([d["ref"],pin,n or "NC"])
with (HERE/"BOM.csv").open("w") as f:
    w=csv.writer(f,lineterminator="\n");w.writerow(["reference","value","footprint","qty"])
    for d in parts:w.writerow([d["ref"],d["val"],d["foot"],1])
print("Board ready",len(tracks),"segments",len(vias),"vias")
