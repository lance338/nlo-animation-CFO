"""Authoring script for the CFO polish Lotties. 60 fps, shape layers only
(ellipse / star / fill / stroke) with layer-level transform keys, so they play
in lottie-web and flame_lottie alike. One-shot, transparent background."""
import json, math, os
FR=60
def st(v): return {"a":0,"k":v}
def an(keys,dim):
    k=[]
    for i,(t,v) in enumerate(keys):
        v=v if isinstance(v,list) else [v]
        d={"t":t,"s":v}
        if i<len(keys)-1:
            if dim=='p': d.update({"o":{"x":0.2,"y":0.6},"i":{"x":0.3,"y":1},"to":[0,0,0],"ti":[0,0,0]})
            else:
                n=len(v); d.update({"o":{"x":[0.2]*n,"y":[0.6]*n},"i":{"x":[0.3]*n,"y":[1]*n}})
        k.append(d)
    return {"a":1,"k":k}
def P(v): return an(v,'p') if isinstance(v[0],tuple) else st(v+[0])
def S(v): return an([(t,(s+[100] if isinstance(s,list) else [s,s,100])) for t,s in v],'s') if isinstance(v,list) else st([v,v,100])
def O(v): return an(v,'o') if isinstance(v,list) else st(v)
def R(v): return an(v,'r') if isinstance(v,list) else st(v)
def rgb(h): return [int(h[i:i+2],16)/255 for i in (1,3,5)]+[1]
TR={"ty":"tr","p":st([0,0]),"a":st([0,0]),"s":st([100,100]),"r":st(0),"o":st(100)}
def fill(c): return {"ty":"fl","c":st(rgb(c)),"o":st(100),"r":1}
def stroke(c,w): return {"ty":"st","c":st(rgb(c)),"o":st(100),"w":st(w),"lc":2,"lj":2}
def ell(d): return {"ty":"el","p":st([0,0]),"s":st([d,d]),"d":1}
def star(pts,outer,inner,round_=0): return {"ty":"sr","sy":1,"d":1,"pt":st(pts),"p":st([0,0]),"r":st(0),"ir":st(inner),"is":st(round_),"or":st(outer),"os":st(round_)}
class Comp:
    def __init__(s,name,size,frames): s.name,s.size,s.frames,s.layers=name,size,frames,[]
    def add(s,nm,shape,paint,p,sc=100,o=100,r=0,ip=0,extra=None):
        s.layers.append({"ddd":0,"ind":len(s.layers)+1,"ty":4,"nm":nm,"sr":1,"ao":0,"bm":0,
          "ks":{"o":O(o),"r":R(r),"p":P(p),"a":st([0,0,0]),"s":S(sc)},
          "shapes":[{"ty":"gr","nm":nm,"it":[shape,paint]+(extra or [])+[TR]}],"ip":ip,"op":s.frames,"st":0})
    def save(s,markers=None):
        d={"v":"5.7.4","fr":FR,"ip":0,"op":s.frames,"w":s.size,"h":s.size,"nm":s.name,"ddd":0,"assets":[],
           "layers":s.layers,"markers":[{"tm":t,"cm":n,"dr":0} for n,t in (markers or {}).items()]}
        json.dump(d,open(f"lottie/{s.name}.json","w"),separators=(',',':'))
        print(s.name,os.path.getsize(f"lottie/{s.name}.json"),'bytes',len(s.layers),'layers')
def radial(c,n,r0,r1,t0,t1,size,colors,cx,shape=None,rot0=0,jit=0):
    for i in range(n):
        a=rot0+i*2*math.pi/n; rr=r1*(1-jit*((i*37)%3)/3)
        p0=[cx+math.cos(a)*r0,cx+math.sin(a)*r0,0]; p1=[cx+math.cos(a)*rr,cx+math.sin(a)*rr,0]
        sh=shape(i) if shape else ell(size)
        c.add(f"bit{i}",sh,fill(colors[i%len(colors)]),[(t0,p0),(t1,p1)],sc=[(t0,0),(t0+3,110),(t1,0)],r=[(t0,0),(t1,90)])

# 1. cfo_pickup_pop: staggered burst. Flash, three rings, then three waves of
#    sparkle stars and dots in white / gold / yellow. Every piece ends outside the rings.
def sparkle(r,k):
    """4-point sparkle with concave sides. k: how deep the sides curve in (0.3 puffy, 0.62 sharp)."""
    v=[[0,-r],[r,0],[0,r],[-r,0]]; t=r*k
    o=[[0,t],[-t,0],[0,-t],[t,0]]; i_=[[0,t],[-t,0],[0,-t],[t,0]]
    return {"ty":"sh","d":1,"ks":{"a":0,"k":{"i":i_,"o":o,"v":v,"c":True}}}
def rect(w,h,rad): return {"ty":"rc","d":1,"s":st([w,h]),"p":st([0,0]),"r":st(rad)}
# Game-collect version: small and snappy. Flash, two thin fast rings, short speed streaks,
# tiny fast dots, then small twinkles that pop in place one after another.
c=Comp("cfo_pickup_pop",420,40); C=210
W_,G_,Y_,P_="#FFFFFF","#FFC400","#FFE45C","#FFF3A0"
def pol(a_deg,r): a=math.radians(a_deg); return [C+math.cos(a)*r,C+math.sin(a)*r,0]
# twinkles: (start frame, angle, distance, size, colour)
for n,(t,ang,dist,size,col) in enumerate([(6,-70,112,12,W_),(9,25,128,9,Y_),(12,150,118,11,W_),(15,-140,134,8,G_),(18,80,140,10,Y_),(21,-20,150,7,W_),(24,200,146,9,P_)]):
    c.add(f"twinkle{n}",sparkle(size,0.62),fill(col),pol(ang,dist),sc=[(t,0),(t+3,125),(t+6,95),(t+9,105),(t+13,0)],r=[(t,0),(t+13,45)],ip=t)
# tiny fast dots
for n,(ang,dist,size,col) in enumerate([(-100,128,4.5,G_),(-35,142,3.5,Y_),(40,124,5,W_),(110,138,3.5,G_),(170,130,4.5,Y_),(245,144,3,P_)]):
    c.add(f"dot{n}",ell(size*2),fill(col),[(2,pol(ang,44)),(17,pol(ang,dist))],sc=[(2,0),(4,120),(11,100),(17,0)],ip=2)
# speed streaks
for n in range(8):
    ang=-90+n*45+ (10 if n%2 else 0)
    c.add(f"streak{n}",rect(5,24 if n%2==0 else 16,2.5),fill(W_ if n%2==0 else Y_),[(1,pol(ang,40)),(11,pol(ang,100 if n%2==0 else 86))],sc=[(1,0),(3,110),(7,100),(11,0)],r=ang+90,ip=1)
c.add("ring2",ell(100),stroke(Y_,3),[C,C],sc=[(5,50),(18,225)],o=[(5,80),(18,0)],ip=5)
c.add("ring1",ell(100),stroke(W_,6),[C,C],sc=[(1,40),(12,185)],o=[(1,95),(12,0)])
c.add("flash",ell(90),fill(W_),[C,C],sc=[(0,20),(3,110),(7,135)],o=[(0,100),(3,90),(7,0)])
c.save({"contact":0,"twinkles":6})
# 2. cfo_soak_ripple: two rings hug the avatar ring, then small sparkles and dots burst out past them
c=Comp("cfo_soak_ripple",420,40); C=210
def pol(a_deg,r): a=math.radians(a_deg); return [C+math.cos(a)*r,C+math.sin(a)*r,0]
for n,(t,ang,dist,size,kind) in enumerate([(3,-80,188,11,'s'),(5,-25,172,4,'d'),(7,35,194,9,'s'),(4,95,176,3.5,'d'),(9,140,190,12,'s'),(6,195,170,4.5,'d'),(11,250,196,8,'s'),(8,305,180,3.5,'d'),(13,-55,200,7,'s')]):
    sh=sparkle(size,0.62) if kind=='s' else ell(size*2)
    c.add(f"bit{n}",sh,fill("#FFFFFF" if n%2==0 else "#FF80FF"),[(t,pol(ang,92)),(t+20,pol(ang,dist))],sc=[(t,0),(t+4,120),(t+12,100),(t+20,0)],r=[(t,0),(t+20,60)] if kind=='s' else 0,ip=t)
c.add("ring2",ell(130),stroke("#FF00FF",5),[C,C],sc=[(8,100),(30,205)],o=[(8,75),(30,0)],ip=8)
c.add("ring1",ell(130),stroke("#FF80FF",9),[C,C],sc=[(0,100),(22,185)],o=[(0,100),(22,0)])
c.save({"contact":0})
# 3. cfo_slot_ping: the tray slot answers
c=Comp("cfo_slot_ping",200,24); C=100
radial(c,6,40,88,0,20,10,["#FF00FF","#FFFFFF"],C,rot0=0.5)
c.add("ring",ell(100),stroke("#FF00FF",7),[C,C],sc=[(0,80),(18,175)],o=[(0,100),(18,0)])
c.save({"arrive":0})
# 4. cfo_bonk: cartoon impact star
c=Comp("cfo_bonk",300,26); C=150
radial(c,6,40,128,2,22,12,["#FFD84A","#FFFFFF"],C,rot0=0.3,shape=lambda i: star(4,13,4))
c.add("inner",star(8,62,30,10),fill("#FFE45C"),[C,C],sc=[(0,0),(4,125),(8,100),(16,0)],r=[(0,-20),(16,25)])
c.add("outer",star(8,96,48,10),fill("#FFFFFF"),[C,C],sc=[(0,0),(4,120),(8,100),(15,0)],r=[(0,10),(15,-18)],o=[(0,100),(9,100),(15,0)])
c.save({"impact":0})
# 5. cfo_feather_puff: Looney Tunes cloud puff
c=Comp("cfo_feather_puff",340,34); C=170
for i in range(7):
    a=i*2*math.pi/7+0.4; r1=96+(i%2)*18
    c.add(f"puff{i}",ell(76-(i%3)*10),fill("#FFFFFF" if i%2 else "#F3EDE4"),
          [(0,[C+math.cos(a)*16,C+math.sin(a)*16,0]),(26,[C+math.cos(a)*r1,C+math.sin(a)*r1-14,0])],
          sc=[(0,30),(7,125),(30,40)],o=[(0,100),(14,95),(30,0)])
c.add("core",ell(120),fill("#FFFFFF"),[C,C],sc=[(0,30),(6,130),(16,90)],o=[(0,100),(6,100),(16,0)])
c.save({"impact":0})
# 6. cfo_dust: landing dust
c=Comp("cfo_dust",200,22); C=100
for i,dx in enumerate([-1,1,-0.55,0.55]):
    c.add(f"dust{i}",ell(34-(i//2)*8),fill("#FFFFFF"),[(0,[C+dx*10,C+10,0]),(20,[C+dx*74,C-6-(i//2)*18,0])],sc=[(0,40),(6,115),(20,30)],o=[(0,90),(20,0)])
c.save({"land":0})
# 7. cfo_spawn_rays: light rays behind an item as it appears
c=Comp("cfo_spawn_rays",320,26); C=160
c.add("glow",ell(120),fill("#FF80FF"),[C,C],sc=[(0,20),(6,120),(22,150)],o=[(0,70),(8,45),(22,0)])
c.add("rays2",star(10,150,16),fill("#FFFFFF"),[C,C],sc=[(0,10),(6,95),(22,80)],o=[(0,0),(4,60),(22,0)],r=[(0,18),(22,40)])
c.add("rays",star(10,128,20),fill("#FFFFFF"),[C,C],sc=[(0,10),(5,105),(20,70)],o=[(0,0),(3,95),(20,0)],r=[(0,0),(20,-22)])
c.save({"spawn":0})
# 8. cfo_bubble_pop: bubble bursts into droplets
c=Comp("cfo_bubble_pop",300,24); C=150
radial(c,9,44,122,0,20,0,["#FFFFFF","#DDF6FF"],C,shape=lambda i: ell(14-(i%3)*3),rot0=0.2,jit=0.3)
c.add("ring",ell(100),stroke("#FFFFFF",6),[C,C],sc=[(0,80),(12,150)],o=[(0,100),(12,0)])
c.save({"pop":0})
# 9. cfo_finish_rays: big round-complete burst. Coloured light beams from the centre,
#    glowing white rings that roll outward one after another, a centre flash and twinkles.
def wedge(a_deg,half_deg,R):
    a=math.radians(a_deg); h=math.radians(half_deg)
    v=[[0,0],[math.cos(a-h)*R,math.sin(a-h)*R],[math.cos(a+h)*R,math.sin(a+h)*R]]
    z=[[0,0],[0,0],[0,0]]
    return {"ty":"sh","d":1,"ks":{"a":0,"k":{"i":z,"o":z,"v":v,"c":True}}}
def gfill(col,R,a0=0.6):
    r,g_,b,_=rgb(col)
    return {"ty":"gf","o":st(100),"r":1,"t":2,"s":st([0,0]),"e":st([R,0]),"g":{"p":2,"k":{"a":0,"k":[0,r,g_,b,1,r,g_,b,0,a0,0.5,a0*0.75,1,0]}}}
c=Comp("cfo_finish_rays",1200,66); C=600; END=66
for n,(dx,dy,t,sz) in enumerate([(-300,-210,8,22),(250,-260,13,18),(380,60,18,24),(-380,90,23,16),(120,300,28,20),(-170,330,12,14),(-60,-380,20,18),(430,-150,26,12)]):
    sh=sparkle(sz,0.62) if n%3 else ell(sz*0.7)
    c.add(f"twinkle{n}",sh,fill("#FFFFFF"),[C+dx,C+dy],sc=[(t,0),(t+5,120),(t+10,90),(t+22,100),(t+30,0)],r=[(t,0),(t+30,45)] if n%3 else 0,ip=t)
# two soft rings, fully faded before they reach the edge of the comp
for n,t in enumerate([4,16]):
    for nm,wd,op in (("core",9,75),("halo",26,20)):
        c.add(f"ring{n}_{nm}",ell(200),stroke("#FFFFFF",wd),[C,C],sc=[(t,15),(t+40,430)],o=[(t,0),(t+4,op),(t+26,op*0.7),(t+40,0)],ip=t)
c.add("flash",ell(220),fill("#FFFFFF"),[C,C],sc=[(0,20),(5,120),(14,170)],o=[(0,90),(5,80),(14,0)])
# eight beams with a radial fade so they never show a hard edge
for n,(a,h,col) in enumerate([(-92,7,"#FFE873"),(-48,4.5,"#FF7FB0"),(-6,8,"#FFF3A0"),(40,5,"#FFB35C"),(86,7,"#FFFFFF"),(132,4.5,"#FF7FB0"),(178,8,"#FFE873"),(224,5,"#FFB35C")]):
    t=2+n%4*2
    c.add(f"beam{n}",wedge(a,h,590),gfill(col,560),[C,C],sc=[(t,0),(t+9,100),(END,103)],o=[(t,0),(t+6,100),(END-22,90),(END-2,0)],r=[(0,0),(END,9)],ip=t)
c.save({"start":0})

# ---------- Pop and praise workshop: four non-firework takes ----------
def ell2(w,h): return {"ty":"el","p":st([0,0]),"s":st([w,h]),"d":1}
def trim(s_keys,e_keys,off=0): return {"ty":"tm","s":an(s_keys,'o'),"e":an(e_keys,'o'),"o":st(off),"m":1}
def glint(c,nm,p,size,t,life,col="#FFFFFF",glowcol="#FFEC8A",sc=None,rot=30,glow=2.6,ip=None):
    sc=sc or [(t,0),(t+4,120),(t+life-5,95),(t+life,0)]
    c.add(nm,sparkle(size,0.66),fill(col),p,sc=sc,r=[(t,0),(t+life,rot)],ip=t if ip is None else ip)
    c.add(nm+"_glow",ell(size*glow*2),gfill(glowcol,size*glow,0.7),p,sc=sc,ip=t if ip is None else ip)
W_,G_,Y_,P_="#FFFFFF","#FFC400","#FFE45C","#FFF3A0"

# A. Halo swirl: a comet of light laps the catch point once, dropping three glints, over a soft glow
c=Comp("cfo_pop_halo",420,42); C=210
RX,RY=92,74
for n,(ang,t) in enumerate([(-50,5),(70,10),(190,15)]):
    a=math.radians(ang); glint(c,f"glint{n}",[C+math.cos(a)*RX,C+math.sin(a)*RY],13-n*2,t,16)
c.add("arc2",ell2(RX*2+26,RY*2+22),stroke(Y_,3),[C,C],r=-10,o=[(4,0),(7,80),(24,70),(30,0)],extra=[trim([(10,0),(30,100)],[(4,0),(20,100)],180)],ip=4)
c.add("arc1",ell2(RX*2,RY*2),stroke(W_,6),[C,C],r=-10,o=[(1,0),(3,100),(22,90),(27,0)],extra=[trim([(8,0),(26,100)],[(1,0),(17,100)],-90)],ip=1)
c.add("core",ell(60),fill(W_),[C,C],sc=[(0,20),(3,110),(8,0)],o=[(0,100),(8,0)])
c.add("glow",ell(260),gfill("#FFEC8A",130,0.55),[C,C],sc=[(0,30),(6,105),(26,90)],o=[(0,0),(4,100),(16,70),(28,0)])
c.save({"contact":0})

# B. Twinkle float: a handful of soft glints appear one by one, twinkle twice and drift up
c=Comp("cfo_pop_twinkle",420,60); C=210
for n,(dx,dy,size,t,col) in enumerate([(-8,-18,17,0,W_),(58,-46,11,6,P_),(-62,-34,13,12,W_),(26,-92,9,18,Y_),(-30,-104,12,24,W_)]):
    L=30; p=[(t,[C+dx,C+dy,0]),(t+L,[C+dx+(6 if n%2 else -6),C+dy-30,0])]
    glint(c,f"glint{n}",p,size,t,L,col=col,sc=[(t,0),(t+4,118),(t+10,78),(t+16,106),(t+22,84),(t+L,0)],rot=(24 if n%2 else -24))
c.add("glow",ell(220),gfill("#FFEC8A",110,0.45),[C,C],sc=[(0,40),(6,100),(20,80)],o=[(0,0),(4,100),(20,0)])
c.save({"contact":0})

# C. Bloom flare: one clean flash. A glow blooms, a cross flare snaps out and collapses
c=Comp("cfo_pop_bloom",420,26); C=210
c.add("star",sparkle(40,0.72),fill(W_),[C,C],sc=[(0,0),(4,125),(9,90),(17,0)],r=[(0,0),(17,45)])
c.add("flareH",rect(300,7,3.5),fill(W_),[C,C],sc=[(0,[0,100]),(4,[100,100]),(8,[70,70]),(15,[0,20])],o=[(0,100),(9,90),(15,0)])
c.add("flareV",rect(7,200,3.5),fill(W_),[C,C],sc=[(1,[100,0]),(5,[100,100]),(9,[70,70]),(16,[20,0])],o=[(1,100),(10,90),(16,0)],ip=1)
c.add("ring",ell(100),stroke(Y_,3),[C,C],sc=[(2,60),(14,190)],o=[(2,70),(14,0)],ip=2)
c.add("glow",ell(300),gfill("#FFEC8A",150,0.75),[C,C],sc=[(0,25),(5,110),(12,80),(22,50)],o=[(0,0),(3,100),(12,70),(22,0)])
c.save({"contact":0})

# D. Gather up: motes of light pull inward and up into the number, which then flashes
c=Comp("cfo_pop_rise",420,36); C=210; TX,TY=C,C-66
for n,(ang,dist,size,t) in enumerate([(200,96,8,0),(-20,92,6,2),(150,74,5,4),(30,80,9,5),(250,84,6,7),(300,90,7,8),(95,70,5,10)]):
    a=math.radians(ang); p0=[C+math.cos(a)*dist,C+math.sin(a)*dist,0]; L=16
    sc=[(t,0),(t+4,115),(t+L-4,85),(t+L,0)]
    c.add(f"mote{n}",ell(size*2) if n%2 else sparkle(size*1.5,0.66),fill(W_),[(t,p0),(t+L,[TX,TY,0])],sc=sc,ip=t)
    c.add(f"mote{n}_glow",ell(size*5),gfill("#FFEC8A",size*2.5,0.7),[(t,p0),(t+L,[TX,TY,0])],sc=sc,ip=t)
c.add("arrive_star",sparkle(22,0.7),fill(W_),[TX,TY],sc=[(18,0),(22,120),(30,0)],r=[(18,0),(30,45)],ip=18)
c.add("arrive_ring",ell(80),stroke(Y_,3),[TX,TY],sc=[(19,50),(31,170)],o=[(19,80),(31,0)],ip=19)
c.add("arrive_glow",ell(200),gfill("#FFEC8A",100,0.7),[TX,TY],sc=[(16,30),(22,105),(34,70)],o=[(16,0),(21,100),(34,0)],ip=16)
c.add("glow",ell(200),gfill("#FFEC8A",100,0.4),[C,C],sc=[(0,40),(5,100),(16,60)],o=[(0,0),(3,100),(16,0)])
c.save({"contact":0,"arrive":20})
