#!/usr/bin/env python3
"""Corgi astronaut slurping ramen in zero gravity - pure stdlib PNG."""
import math, os, struct, sys, zlib

W = H = 1024
buf = bytearray(W * H * 3)

def clamp(v): return 0 if v < 0 else 255 if v > 255 else int(v)

def px(x, y, c, a=255):
    x = int(x); y = int(y)
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        if a >= 255:
            buf[i], buf[i+1], buf[i+2] = c[0], c[1], c[2]
        else:
            t = a / 255.0
            buf[i]   = clamp(buf[i]   * (1-t) + c[0]*t)
            buf[i+1] = clamp(buf[i+1] * (1-t) + c[1]*t)
            buf[i+2] = clamp(buf[i+2] * (1-t) + c[2]*t)

def rect(x0, y0, x1, y1, c, a=255):
    for y in range(max(0,int(y0)), min(H,int(y1))):
        for x in range(max(0,int(x0)), min(W,int(x1))):
            px(x, y, c, a)

def ellipse(cx, cy, rx, ry, c, a=255, rot=0.0):
    ca, sa = math.cos(rot), math.sin(rot)
    R = max(rx, ry) + 2
    for y in range(int(cy-R), int(cy+R)+1):
        for x in range(int(cx-R), int(cx+R)+1):
            dx, dy = x-cx, y-cy
            u = dx*ca + dy*sa; v = -dx*sa + dy*ca
            if (u/rx)**2 + (v/ry)**2 <= 1.0:
                px(x, y, c, a)

def circle(cx, cy, r, c, a=255): ellipse(cx, cy, r, r, c, a)

def ring(cx, cy, r, wdt, c, a=255):
    R = r + wdt
    for y in range(int(cy-R), int(cy+R)+1):
        for x in range(int(cx-R), int(cx+R)+1):
            d = math.hypot(x-cx, y-cy)
            if abs(d - r) <= wdt/2: px(x, y, c, a)

def poly(pts, c, a=255):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    for y in range(int(min(ys)), int(max(ys))+1):
        for x in range(int(min(xs)), int(max(xs))+1):
            inside = False; j = len(pts)-1
            for i in range(len(pts)):
                xi, yi = pts[i]; xj, yj = pts[j]
                if (yi > y) != (yj > y) and x < (xj-xi)*(y-yi)/(yj-yi)+xi:
                    inside = not inside
                j = i
            if inside: px(x, y, c, a)

def line(x0, y0, x1, y1, wdt, c, a=255):
    n = max(2, int(math.hypot(x1-x0, y1-y0)*2))
    for i in range(n+1):
        t = i/n
        circle(x0+(x1-x0)*t, y0+(y1-y0)*t, wdt/2, c, a)

def bezier(p0, p1, p2, p3, wdt, c, a=255, steps=140):
    for i in range(steps+1):
        t = i/steps; u = 1-t
        x = u**3*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t**3*p3[0]
        y = u**3*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t**3*p3[1]
        circle(x, y, wdt/2, c, a)

def heart(cx, cy, s, c, a=255):
    circle(cx-s*0.45, cy-s*0.25, s*0.52, c, a)
    circle(cx+s*0.45, cy-s*0.25, s*0.52, c, a)
    poly([(cx-s*0.92, cy-s*0.05), (cx+s*0.92, cy-s*0.05), (cx, cy+s*1.05)], c, a)

def sparkle(cx, cy, s, c, a=255):
    poly([(cx, cy-s), (cx+s*0.22, cy-s*0.22), (cx+s, cy), (cx+s*0.22, cy+s*0.22),
          (cx, cy+s), (cx-s*0.22, cy+s*0.22), (cx-s, cy), (cx-s*0.22, cy-s*0.22)], c, a)

# palette
INK   = (74, 44, 26)
CREAM = (255, 243, 214); CREAM2 = (255, 224, 178)
TEAL  = (38, 138, 150); TEALD = (24, 96, 110); METAL = (168, 196, 200)
NAVY  = (18, 32, 74); NAVY2 = (30, 52, 110)
EARTH = (52, 140, 220); EARTHG = (72, 190, 120)
ORANGE= (240, 150, 62); ORANGED=(214, 116, 40); CREAMF=(255, 246, 230)
PINK  = (255, 150, 170); PINKD = (240, 100, 130)
RED   = (222, 52, 52); REDD  = (178, 34, 40)
WHITE = (255, 255, 255); SUIT = (250, 250, 252); SUITS=(214, 224, 236)
NOODLE= (255, 205, 92); NOODLED=(232, 168, 52)
YELLOW= (255, 196, 48); GREEN = (84, 190, 96)

def draw():
    # ---- cabin background: warm cream gradient + panels ----
    for y in range(H):
        t = y / H
        c = tuple(clamp(CREAM[i]*(1-t) + CREAM2[i]*t) for i in range(3))
        rect(0, y, W, y+1, c)
    # soft wall panels
    for (x0,y0,x1,y1) in [(28,28,470,300),(28,640,330,996),(560,640,996,996)]:
        rect(x0,y0,x1,y1,(255,238,200))
        line(x0,y0,x1,y0,5,(236,198,150)); line(x0,y1,x1,y1,5,(236,198,150))
        line(x0,y0,x0,y1,5,(236,198,150)); line(x1,y0,x1,y1,5,(236,198,150))
        for (rx,ry) in [(x0+18,y0+18),(x1-18,y0+18),(x0+18,y1-18),(x1-18,y1-18)]:
            circle(rx,ry,6,(220,180,130))
    # little wall lights / stickers
    circle(96,120,26,YELLOW); circle(96,120,18,(255,226,140)); ring(96,120,26,5,INK)
    sparkle(180,96,23,PINKD); sparkle(90,240,19,TEAL)
    heart(150,330,17,PINK,200)
    # little instrument panel on the cabin wall: screen, waveform, buttons
    rect(322,46,458,142,INK); rect(328,52,452,136,TEALD)
    rect(338,62,442,104,NAVY)
    bezier((346,88),(368,66),(386,102),(404,80),5,GREEN)
    bezier((404,80),(416,68),(428,96),(438,84),5,YELLOW)
    for i,col in enumerate([RED,YELLOW,GREEN,PINKD]):
        circle(352+i*30,121,9,col); ring(352+i*30,121,9,3,INK)
    # star stickers stuck on the lower wall panels
    sparkle(80,824,27,YELLOW); circle(80,824,8,PINKD)
    # floor-ish soft shadow blobs
    ellipse(430,930,330,52,(238,196,150),120)
    ellipse(730,940,240,44,(238,196,150),120)

    # ---- giant porthole, upper right ----
    pcx, pcy, pr = 728, 292, 288
    circle(pcx,pcy,pr+10,INK)
    circle(pcx,pcy,pr,TEALD)
    circle(pcx,pcy,pr-26,METAL)
    circle(pcx,pcy,pr-52,INK)
    # space inside (clip by drawing only within inner circle via distance check in loops below)
    ir = pr-58
    for y in range(pcy-ir, pcy+ir+1):
        for x in range(pcx-ir, pcx+ir+1):
            d = math.hypot(x-pcx, y-pcy)
            if d <= ir:
                t = (y-(pcy-ir))/(2*ir)
                c = tuple(clamp(NAVY[i]*(1-t)+NAVY2[i]*t) for i in range(3))
                px(x,y,c)
    # stars in porthole
    stars = [(560,150),(620,110),(700,140),(810,105),(900,170),(585,260),(880,300),
             (650,210),(770,190),(920,250),(610,330),(850,120),(735,95)]
    for i,(sx,sy) in enumerate(stars):
        if math.hypot(sx-pcx,sy-pcy) < ir-14:
            sparkle(sx,sy,10 if i%3 else 15,WHITE)
            circle(sx,sy,3,WHITE)
    # moon
    circle(872,168,34,(246,240,214)); circle(858,158,8,(224,214,186)); circle(884,182,6,(224,214,186))
    ring(872,168,34,4,INK)
    # Earth: a big blue-green curve filling the lower half of the porthole,
    # so the planet is the first thing read through the glass.
    ecx, ecy, erad = 728, 648, 358
    # soft atmosphere glow hugging the outside of the curve
    for y in range(pcy-ir, pcy+ir+1):
        for x in range(pcx-ir, pcx+ir+1):
            if math.hypot(x-pcx,y-pcy) <= ir:
                d = math.hypot(x-ecx, y-ecy)
                if erad < d <= erad+11:
                    px(x,y,(150,220,255),185)
                elif erad+11 < d <= erad+24:
                    px(x,y,(120,200,255),85)
    for y in range(pcy-ir, pcy+ir+1):
        for x in range(pcx-ir, pcx+ir+1):
            if math.hypot(x-pcx,y-pcy) <= ir and math.hypot(x-ecx,y-ecy) <= erad:
                px(x,y,EARTH)
    # bright rim just inside the curve, like sunlit atmosphere
    for y in range(pcy-ir, pcy+ir+1):
        for x in range(pcx-ir, pcx+ir+1):
            if math.hypot(x-pcx,y-pcy) <= ir:
                d = math.hypot(x-ecx, y-ecy)
                if erad-9 <= d <= erad:
                    px(x,y,(170,228,255),200)
    # continents: each landmass is a cluster of merged ellipses, so the
    # coastline reads as one smooth organic shape, spread across the curve
    def land(cx0, cy0, blobs):
        for (ox,oy,erx,ery,rot) in blobs:
            ex, ey = cx0+ox, cy0+oy
            R=int(max(erx,ery))+2; ca,sa=math.cos(rot),math.sin(rot)
            for y in range(ey-R,ey+R+1):
                for x in range(ex-R,ex+R+1):
                    dx,dy=x-ex,y-ey; u=dx*ca+dy*sa; v=-dx*sa+dy*ca
                    if (u/erx)**2+(v/ery)**2<=1 and math.hypot(x-pcx,y-pcy)<=ir and math.hypot(x-ecx,y-ecy)<=erad-4:
                        px(x,y,EARTHG)
    land(618, 392, [(0,0,66,30,-0.35),(-38,14,36,20,-0.2),(34,10,40,22,0.25),(6,22,44,20,0.0)])
    land(824, 420, [(0,0,74,34,0.3),(-44,8,38,20,0.1),(40,14,42,22,-0.25),(-4,26,48,20,0.05)])
    land(722, 362, [(0,0,46,20,0.1),(-26,10,28,15,-0.3),(28,8,30,16,0.3)])
    land(668, 458, [(0,0,52,24,0.2),(-30,10,30,16,0.0),(32,8,32,17,-0.2)])
    land(792, 486, [(0,0,56,22,-0.15),(-32,8,30,15,0.2),(34,6,30,15,-0.3)])
    land(560, 446, [(0,0,26,15,0.4),(16,10,18,11,0.1)])
    land(900, 452, [(0,0,24,14,-0.3),(-14,10,16,10,0.2)])
    # clouds: wide flattened streaks layered at low alpha, melting into
    # each other instead of separate bubble circles
    def cloud(cx0, cy0, wid):
        # a row of heavily overlapping flattened puffs drawn solid, so
        # they merge into one scalloped cloud with no internal seams
        puffs = [(-0.82,6,0.34,10),(-0.45,-3,0.42,15),(0.0,-7,0.48,18),
                 (0.45,-3,0.42,15),(0.82,6,0.34,10),(0.0,6,0.72,12)]
        for (fx,oy,fr,ery) in puffs:
            ex, ey, erx = cx0+fx*wid, cy0+oy, fr*wid
            for y in range(int(ey-ery)-2,int(ey+ery)+3):
                for x in range(int(ex-erx)-2,int(ex+erx)+3):
                    if ((x-ex)/erx)**2+((y-ey)/ery)**2<=1 and math.hypot(x-pcx,y-pcy)<=ir and math.hypot(x-ecx,y-ecy)<=erad-3:
                        px(x,y,(238,249,255))
    cloud(648, 372, 62); cloud(838, 392, 68); cloud(735, 432, 58)
    cloud(600, 430, 44); cloud(792, 350, 50); cloud(880, 466, 42)
    # atmosphere rim + porthole bolts + glass shine
    ring(pcx,pcy,ir-4,7,(140,210,255),160)
    for k in range(10):
        ang = k*math.tau/10 + 0.31
        bx, by = pcx+math.cos(ang)*(pr-39), pcy+math.sin(ang)*(pr-39)
        circle(bx,by,11,TEALD); circle(bx-3,by-3,4,WHITE,200)
    ellipse(625,165,62,20,WHITE,42,rot=-0.6)
    ellipse(585,205,34,12,WHITE,32,rot=-0.6)

    # ---- red tether: one whole loose loop inside the frame, from the
    # backpack down and curling back up to a metal hook at its free end ----
    bezier((385,645),(300,700),(265,805),(175,820),20,INK)
    bezier((385,645),(300,700),(265,805),(175,820),13,RED)
    bezier((175,820),(95,832),(58,770),(92,716),20,INK)
    bezier((175,820),(95,832),(58,770),(92,716),13,RED)
    for (tx2,ty2) in [(252,792),(142,820),(76,764)]:
        circle(tx2,ty2,7,WHITE,190)
    ring(106,702,17,8,INK); ring(106,702,17,4,METAL)
    circle(124,688,10,YELLOW); ring(124,688,10,4,INK)

    # ---- backpack behind body ----
    ellipse(262,600,96,138,INK,rot=0.35)
    ellipse(262,600,86,128,TEAL,rot=0.35)
    ellipse(240,545,52,66,(70,170,182),rot=0.35)
    circle(300,505,20,YELLOW); ring(300,505,20,5,INK)
    rect(215,640,300,668,TEALD); rect(215,640,300,652,(70,170,182))

    # ---- tail (fluffy, wagging out past the backpack) ----
    ellipse(228,726,44,30,INK,rot=-0.65)
    ellipse(228,726,37,24,ORANGE,rot=-0.65)
    ellipse(206,710,22,16,CREAMF,rot=-0.65)

    # ---- body: white suit, diagonal float ----
    ellipse(445,625,205,168,INK,rot=-0.32)
    ellipse(445,625,194,157,SUIT,rot=-0.32)
    ellipse(470,665,128,104,CREAMF,rot=-0.32)          # belly
    ellipse(400,545,110,52,WHITE,150,rot=-0.32)        # suit highlight
    # suit belt + chest panel + buttons
    bezier((330,700),(440,760),(540,735),(590,650),26,INK)
    bezier((330,700),(440,760),(540,735),(590,650),18,TEAL)
    ellipse(505,585,62,48,INK,rot=-0.32)
    ellipse(505,585,55,41,(226,238,248),rot=-0.32)
    for i,col in enumerate([RED,YELLOW,GREEN]):
        circle(478+i*30,578,11,col); ring(478+i*30,578,11,3,INK)
    rect(478,598,538,610,TEAL)
    # mission patch: heart planet
    circle(392,600,30,NAVY2); ring(392,600,30,4,INK)
    heart(392,600,15,PINK); sparkle(410,582,8,WHITE)

    # ---- back legs: short, bent, kicking opposite ways (zero-g paddle) ----
    # left leg: bent at knee, paw paddling down-left
    line(375,740,318,790,66,INK); line(375,740,318,790,54,SUIT)
    line(318,790,272,848,60,INK); line(318,790,272,848,48,SUIT)
    ellipse(258,866,54,38,INK,rot=0.45); ellipse(258,866,46,31,ORANGE,rot=0.45)
    ellipse(240,882,27,18,CREAMF,rot=0.45)
    for dx in (-15,0,15): circle(238+dx,866+dx//3,7,PINKD)
    # right leg: kicked down, paw visible in gap left of the cup
    line(530,735,512,800,66,INK); line(530,735,512,800,54,SUIT)
    ellipse(508,828,52,38,INK,rot=-0.15); ellipse(508,828,44,31,ORANGE,rot=-0.15)
    ellipse(508,844,26,17,CREAMF,rot=-0.15)
    for dx in (-16,0,16): circle(508+dx,820,7,PINKD)

    # ---- waving arm (left, raised clear of helmet, paw beans to viewer) ----
    line(330,550,215,438,60,INK); line(330,550,215,438,48,SUIT)
    circle(192,408,54,INK); circle(192,408,46,ORANGE)
    ellipse(192,424,20,17,CREAMF)
    ellipse(192,430,15,12,PINKD)
    for dx in (-27,-9,9,27): circle(192+dx,394-abs(dx)//5,9,PINKD)

    # ---- head inside glass helmet ----
    hx, hy = 400, 352
    # ears upright inside helmet
    for sgn in (-1,1):
        ex = hx + sgn*96
        # tall upright corgi ears: wide base, soft point
        ellipse(ex,hy-108,36,72,INK,rot=sgn*0.18)
        ellipse(ex,hy-108,29,64,ORANGE,rot=sgn*0.18)
        ellipse(ex,hy-102,15,42,PINK,rot=sgn*0.18)
        ellipse(ex,hy-118,8,26,(255,190,205),rot=sgn*0.18)
    # chubby head
    ellipse(hx,hy,142,126,INK)
    ellipse(hx,hy,133,117,ORANGE)
    ellipse(hx-88,hy+38,52,58,ORANGED,120)   # cheek shading
    ellipse(hx+88,hy+38,52,58,ORANGED,120)
    # white muzzle / forehead blaze
    ellipse(hx,hy+52,88,66,CREAMF)
    poly([(hx-26,hy-112),(hx+26,hy-112),(hx+14,hy-18),(hx-14,hy-18)],CREAMF)
    ellipse(hx,hy-30,34,44,CREAMF)
    # blush
    ellipse(hx-96,hy+44,30,17,PINK,210,rot=0.25)
    ellipse(hx+96,hy+44,30,17,PINK,210,rot=-0.25)
    # big expressive eyes looking toward noodles (right-down)
    for sgn in (-1,1):
        ex = hx + sgn*58
        ellipse(ex,hy-6,27,34,INK)
        ellipse(ex,hy-6,23,30,(46,28,20))
        circle(ex+8,hy-18,10,WHITE); circle(ex-7,hy+8,5,WHITE)
        # upper lash line
        bezier((ex-24,hy-26),(ex-6,hy-42),(ex+14,hy-42),(ex+25,hy-24),7,INK)
    # brows raised happy
    bezier((hx-88,hy-62),(hx-62,hy-76),(hx-40,hy-74),(hx-28,hy-60),7,INK)
    bezier((hx+28,hy-60),(hx+42,hy-76),(hx+64,hy-76),(hx+88,hy-62),7,INK)
    # tiny nose
    ellipse(hx,hy+34,20,14,INK); ellipse(hx-6,hy+29,7,5,WHITE,220)
    # open slurp mouth + little tongue
    ellipse(hx+6,hy+78,34,30,INK)
    ellipse(hx+6,hy+78,28,24,(140,44,44))
    ellipse(hx+6,hy+92,20,13,PINKD)
    ellipse(hx+6,hy+88,13,7,PINK)
    # helmet glass + rim
    ring(hx,hy-6,178,10,INK)
    ring(hx,hy-6,172,7,METAL)
    ellipse(hx-92,hy-108,74,30,WHITE,95,rot=-0.65)
    ellipse(hx-118,hy-62,40,16,WHITE,70,rot=-0.65)
    circle(hx+150,hy+96,17,YELLOW); ring(hx+150,hy+96,17,5,INK)  # helmet knob
    # collar ring joining helmet to suit
    bezier((hx-120,hy+150),(hx-40,hy+196),(hx+70,hy+196),(hx+128,hy+140),30,INK)
    bezier((hx-120,hy+150),(hx-40,hy+196),(hx+70,hy+196),(hx+128,hy+140),20,TEAL)

    # ---- ramen cup, big, lower right ----
    cupx, cupy = 728, 742   # rim centre
    # cup shadow / body trapezoid with rounded bottom
    poly([(cupx-168,cupy),(cupx+168,cupy),(cupx+128,cupy+196),(cupx-128,cupy+196)],INK)
    poly([(cupx-158,cupy+4),(cupx+158,cupy+4),(cupx+120,cupy+186),(cupx-120,cupy+186)],RED)
    ellipse(cupx,cupy+188,122,26,RED)
    ellipse(cupx,cupy+188,122,26,INK)  # will be overdrawn below to leave outline edge
    ellipse(cupx,cupy+184,116,22,REDD)
    # white band + label
    poly([(cupx-146,cupy+62),(cupx+146,cupy+62),(cupx+136,cupy+150),(cupx-136,cupy+150)],WHITE)
    heart(cupx-108,cupy+104,17,PINKD); heart(cupx+108,cupy+104,17,PINKD)
    # RAMEN pixel text
    FONT = {
        'R':["1110","1001","1001","1110","1010","1001","1001"],
        'A':["0110","1001","1001","1111","1001","1001","1001"],
        'M':["10001","11011","10101","10101","10001","10001","10001"],
        'E':["1111","1000","1000","1110","1000","1000","1111"],
        'N':["1001","1101","1011","1001","1001","1001","1001"],
    }
    word = "RAMEN"; scale = 8
    widths = [len(FONT[ch][0])*scale for ch in word]
    total = sum(widths) + (len(word)-1)*7
    tx = cupx - total//2; ty = cupy + 72
    for ch in word:
        glyph = FONT[ch]
        for r,row in enumerate(glyph):
            for c,ch2 in enumerate(row):
                if ch2 == '1':
                    rect(tx+c*scale, ty+r*scale, tx+(c+1)*scale, ty+(r+1)*scale, REDD)
        tx += len(glyph[0])*scale + 7
    # broth surface
    ellipse(cupx,cupy,172,52,INK)
    ellipse(cupx,cupy,163,45,(255,176,84))
    ellipse(cupx,cupy-2,146,37,(255,196,110))
    # noodle swirls on broth + toppings in cup
    for (sx,sy,sr) in [(cupx-80,cupy-4,34),(cupx+10,cupy+8,40),(cupx+92,cupy-6,32)]:
        ring(sx,sy,sr,7,NOODLE); ring(sx,sy,sr-13,6,NOODLED)
    # narutomaki in cup
    circle(cupx-118,cupy+2,26,WHITE); ring(cupx-118,cupy+2,26,4,INK)
    for k in range(200):
        t=k/200*math.tau*2.2; r=3+t*2.5
        circle(cupx-118+math.cos(t)*r, cupy+2+math.sin(t)*r*0.8, 3.5, PINKD)
    # egg half in cup
    ellipse(cupx+122,cupy+8,34,24,WHITE); ring(cupx+122,cupy+8,30,3,INK)
    circle(cupx+122,cupy+8,15,(255,170,40)); circle(cupx+117,cupy+3,5,(255,205,110))
    # green onion bits
    for (gx,gy) in [(cupx-40,cupy-18),(cupx+52,cupy-16),(cupx-8,cupy+20),(cupx+70,cupy+18)]:
        ring(gx,gy,8,5,GREEN)

    # ---- chopstick arm reaching to cup ----
    line(560,560,668,610,58,INK); line(560,560,668,610,46,SUIT)
    circle(682,616,42,INK); circle(682,616,35,ORANGE)
    ellipse(682,628,20,16,CREAMF)

    # ---- lifted noodle curtain from chopsticks ----
    # wavy strands hanging from a high point above cup to broth
    top_x, top_y = 742, 512
    # thick, curly curtain: eleven fat strands with a stronger wave,
    # fanning from the chopstick bundle down into the broth
    for i in range(11):
        ox = -80 + i*16
        pts_top = (top_x+ox*0.38, top_y+abs(i-5)*4)
        pts_bot = (cupx+ox, cupy-14)
        steps = 64
        for rad, col in [(8.2, INK), (5.4, NOODLE)]:
            for s in range(steps+1):
                t = s/steps
                x = pts_top[0]+(pts_bot[0]-pts_top[0])*t + math.sin(t*11+i*1.9)*13*(1-t*0.35)
                y = pts_top[1]+(pts_bot[1]-pts_top[1])*t
                circle(x,y,rad,col)
    # noodle bundle at top: a tall mound of coiled loops gripped by the
    # chopsticks, anchoring the curtain (not a flat oval)
    ellipse(top_x,top_y+2,62,42,INK,rot=0.10)
    ellipse(top_x,top_y+2,54,35,NOODLE,rot=0.10)
    for (ox,oy,rx,ry,rot) in [(-34,-10,25,16,-0.4),(-10,-20,27,17,0.2),(18,-16,26,16,-0.2),
                              (38,0,22,15,0.4),(-24,10,26,15,0.3),(6,8,28,16,-0.3),(30,17,20,12,0.1)]:
        ellipse(top_x+ox,top_y+oy,rx,ry,(242,186,74),rot=rot)
        ellipse(top_x+ox,top_y+oy,rx*0.72,ry*0.66,NOODLE,rot=rot)
    for k in range(4):
        bx = top_x-36+k*24
        bezier((bx,top_y-26),(bx+14,top_y-8),(bx-12,top_y+10),(bx+4,top_y+28),4,NOODLED)

    # chopsticks over noodles, held by paw
    line(682,616,806,486,15,INK); line(682,616,806,486,9,(150,96,52))
    line(696,640,828,528,15,INK); line(696,640,828,528,9,(170,112,62))
    circle(682,616,34,ORANGE)  # paw over stick ends
    ellipse(682,628,20,16,CREAMF)
    for dx in (-16,0,16): circle(682+dx,600,7,PINKD)

    # ---- one long slurp strand: noodle bundle -> mouth ----
    mx, my = hx+10, hy+80
    # main strand sags in a happy arc; second strand shorter and lower
    bezier((top_x-40,top_y+4),(645,448),(515,472),(mx+16,my+4),17,INK)
    bezier((top_x-40,top_y+4),(645,448),(515,472),(mx+16,my+4),11,NOODLE)
    bezier((top_x-34,top_y+22),(625,512),(540,540),(mx+22,my+18),13,INK)
    bezier((top_x-34,top_y+22),(625,512),(540,540),(mx+22,my+18),8,NOODLE)
    # redraw mouth over strand end so it clearly enters mouth
    ellipse(mx-4,my-2,30,26,INK); ellipse(mx-4,my-2,24,20,(140,44,44))
    ellipse(mx-4,my+12,17,11,PINKD)

    # ---- floating toppings + spoon + mini noodle spiral ----
    # narutomaki floating (clear of tether)
    circle(128,612,34,INK); circle(128,612,30,WHITE)
    for k in range(220):
        t=k/220*math.tau*2.4; r=3+t*3.0
        circle(128+math.cos(t)*r, 612+math.sin(t)*r, 4.5, PINKD)
    # egg floating
    ellipse(902,640,44,34,INK,rot=0.4); ellipse(902,640,38,28,WHITE,rot=0.4)
    circle(902,640,19,(255,170,40)); circle(895,632,6,(255,205,110))
    # green onion rings floating
    for (gx,gy,gr) in [(120,900,15),(945,860,14)]:
        circle(gx,gy,gr,WHITE); ring(gx,gy,gr-2,7,GREEN); ring(gx,gy,gr,3,INK)
    # spoon floating right
    line(880,700,940,790,13,INK); line(880,700,940,790,8,METAL)
    ellipse(866,682,36,26,INK,rot=-0.7); ellipse(866,682,30,20,METAL,rot=-0.7)
    ellipse(860,676,18,11,WHITE,170,rot=-0.7)
    # mini noodle spiral floating left-top (dense steps = smooth strand)
    for k in range(260):
        t=k/260*math.tau*2.6; r=3+t*3.4
        circle(96+math.cos(t)*r, 500+math.sin(t)*r*0.85, 6.5, INK)
    for k in range(260):
        t=k/260*math.tau*2.6; r=3+t*3.4
        circle(96+math.cos(t)*r, 500+math.sin(t)*r*0.85, 4, NOODLE)
    bezier((140,528),(168,552),(150,580),(176,596),11,INK)
    bezier((140,528),(168,552),(150,580),(176,596),6,NOODLE)
    # pink fish-cake ball floating low, clear of the paws
    circle(408,918,24,INK); circle(408,918,19,PINK)
    bezier((394,908),(408,898),(424,908),(422,922),5,PINKD)

    # ---- a few larger floating toppings, evenly spaced clear of the rim ----
    # small narutomaki escaping toward the right wall
    circle(918,552,26,INK); circle(918,552,22,WHITE)
    for k in range(180):
        t=k/180*math.tau*2.3; r=2+t*2.1
        circle(918+math.cos(t)*r, 552+math.sin(t)*r, 3.6, PINKD)
    # egg half tumbling near the top-left panel
    ellipse(264,86,36,26,INK,rot=-0.4); ellipse(264,86,30,20,WHITE,rot=-0.4)
    circle(264,86,14,(255,170,40)); circle(258,80,5,(255,205,110))
    # corn slice bobbing below the suit, between paw and cup
    circle(548,902,22,INK); circle(548,902,18,YELLOW)
    for (ox,oy) in [(-9,-8),(3,-11),(11,-2),(-11,4),(0,2),(10,9),(-4,12)]:
        circle(548+ox,902+oy,4,(255,226,120))
    # one glossy broth droplet flung off the curtain
    for (dx,dy,dr) in [(824,630,13)]:
        ellipse(dx,dy,dr,dr*1.25,INK,rot=0.5)
        ellipse(dx,dy,dr-3.5,(dr-3.5)*1.25,(255,150,50),rot=0.5)
        circle(dx-dr*0.3,dy-dr*0.45,dr*0.28,WHITE,210)

    # ---- heart-shaped steam above cup (pink with soft white core) ----
    heart(612,660,22,PINKD,235); heart(612,658,16,PINK,235); heart(606,652,6,WHITE,220)
    heart(858,588,19,PINKD,235); heart(858,586,13,PINK,235); heart(853,581,5,WHITE,220)
    heart(700,664,14,PINKD,225); heart(700,662,10,PINK,225)
    sparkle(492,84,17,TEAL); sparkle(64,318,16,PINKD); sparkle(968,728,16,YELLOW)

def write_png(path):
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw += buf[y*W*3:(y+1)*W*3]
    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag+data) & 0xffffffff)
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)

def main():
    draw()
    out = sys.argv[1] if len(sys.argv) > 1 else None
    if not out:
        out = "/output/entry.png" if os.path.isdir("/output") else "entry.png"
    d = os.path.dirname(os.path.abspath(out))
    os.makedirs(d, exist_ok=True)
    write_png(out)

if __name__ == "__main__":
    main()
