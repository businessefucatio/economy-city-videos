"""MASTER CHARACTER - 'Max Margin'. Do not edit between episodes.
Origin = between the feet. Height about 820 units at scale 1."""
import math, random, skia

def C(h, a=255):
    return skia.Color(int(h[0:2],16), int(h[2:4],16), int(h[4:6],16), a)

SKIN, SKIN_D, HAIR, HAIR_L = "F4C7A1", "D99E78", "6B3E1F", "8F572C"
SUIT, SUIT_L, SHIRT, TIE, INK = "17171C", "34343F", "FFFFFF", "050507", "0B0B10"

def fill(c): return skia.Paint(AntiAlias=True, Color=C(c))
def line(c, w): return skia.Paint(AntiAlias=True, Color=C(c), Style=skia.Paint.kStroke_Style,
    StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)

def poly(cv, pts, c, outline=6):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close(); cv.drawPath(p, fill(c))
    if outline: cv.drawPath(p, line(INK, outline))

def limb(cv, pts, w, c):
    p = skia.Path(); p.moveTo(*pts[0]); p.quadTo(*pts[1], *pts[2])
    cv.drawPath(p, line(INK, w+12)); cv.drawPath(p, line(c, w))

# Curl positions are fixed by a constant seed: identical in every frame and episode.
_r = random.Random(7)
CURLS = []
for i in range(19):                      # outer crown
    a = math.radians(178 + i*(184/18))
    CURLS.append((math.cos(a)*132, -12+math.sin(a)*138, 34+_r.random()*8))
for i in range(11):                      # fringe
    x = -110 + i*22
    CURLS.append((x, -112 - 18*math.cos(x/110*1.4) + _r.random()*10, 27+_r.random()*6))

POSES = {  # (left elbow, left hand, right elbow, right hand)
    "rest":    ((-145,-385), (-125,-280), (145,-385), (125,-280)),
    "explain": ((-175,-390), (-230,-465), (175,-390), (230,-465)),
    "point":   ((-145,-385), (-125,-280), (185,-500), (270,-610)),
    "shrug":   ((-170,-385), (-240,-510), (170,-385), (240,-510)),
    "shades":  ((-145,-385), (-125,-280), (220,-470), (125,-640)),
    "cross":   ((-160,-360), (75,-405),  (160,-360), (-75,-375)),
}

def mix(a, b, t): return tuple((a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t) for a, b in zip(a, b))

def draw(cv, x, y, s=1.0, pose="rest", prev="rest", t=1.0, mouth=0.0, walk=None, clock=0.0, brow=0.0):
    arms = mix(POSES[prev], POSES[pose], t)
    bob = math.sin(clock*3.2)*5 if walk is None else -abs(math.sin(walk))*18
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    cv.drawOval(skia.Rect(-170,-20,170,24), skia.Paint(AntiAlias=True, Color=C("000000",70)))
    sw = 0 if walk is None else math.sin(walk)*60
    for side, d in ((-1, sw), (1, -sw)):
        foot = (side*55+d, -18-max(0, d)*.3)
        limb(cv, [(side*45,-270+bob), (side*52+d*.5,-145), foot], 46, SUIT)
        cv.drawOval(skia.Rect(foot[0]-48, foot[1]-22, foot[0]+52, foot[1]+20), fill(INK))
        cv.drawOval(skia.Rect(foot[0]-20, foot[1]-17, foot[0]+20, foot[1]-9), fill(SUIT_L))
    cv.translate(0, bob)
    poly(cv, [(-105,-505),(105,-505),(92,-250),(-92,-250)], SUIT)
    poly(cv, [(-52,-505),(52,-505),(0,-355)], SHIRT, 4)
    poly(cv, [(-16,-488),(16,-488),(11,-462),(-11,-462)], TIE, 0)
    poly(cv, [(-11,-462),(11,-462),(24,-372),(0,-345),(-24,-372)], TIE, 0)
    poly(cv, [(-58,-508),(-100,-460),(-6,-320),(-30,-440)], SUIT_L, 4)
    poly(cv, [(58,-508),(100,-460),(6,-320),(30,-440)], SUIT_L, 4)
    cv.drawCircle(0,-300,8, fill(SUIT_L))
    for sh, el, hd in ((-92, arms[0], arms[1]), (92, arms[2], arms[3])):
        limb(cv, [(sh,-475), el, hd], 48, SUIT)
        dx, dy = hd[0]-el[0], hd[1]-el[1]; n = math.hypot(dx, dy) or 1
        cv.drawLine(hd[0]-dx/n*14, hd[1]-dy/n*14, hd[0], hd[1], line(SHIRT, 40))
        hx, hy = hd[0]+dx/n*24, hd[1]+dy/n*24
        cv.drawCircle(hx, hy, 29, fill(SKIN)); cv.drawCircle(hx, hy, 29, line(INK, 6))
    # head
    cv.translate(0, -645); cv.rotate(math.sin(clock*1.7)*1.8)
    for cx, cy, r in CURLS[:19]:
        cv.drawCircle(cx, cy, r+6, fill(INK))
    for cx, cy, r in CURLS[:19]:
        cv.drawCircle(cx, cy, r, fill(HAIR))
    for ex in (-122, 122):
        cv.drawCircle(ex, 12, 28, fill(SKIN)); cv.drawCircle(ex, 12, 28, line(INK, 6))
    face = skia.Rect(-118,-130,118,142)
    cv.drawOval(face, fill(SKIN)); cv.drawOval(face, line(INK, 7))
    for cx, cy, r in CURLS[19:]:
        cv.drawCircle(cx, cy, r, fill(HAIR)); 
    for cx, cy, r in CURLS:
        cv.drawArc(skia.Rect(cx-r*.55, cy-r*.55, cx+r*.55, cy+r*.55), 190, 210, False, line(HAIR_L, 6))
    for side in (-1, 1):
        lift = brow*14 if side == 1 else 0
        cv.drawLine(side*30, -55-lift*.4, side*90, -62-lift, line(HAIR, 13))
        lens = skia.Rect(side*58-50, -36, side*58+50, 28)
        cv.drawRoundRect(lens, 22, 26, fill(INK))
        cv.drawLine(side*58-28, -20, side*58-8, -24, line("8FA3C8", 8))
    cv.drawLine(-10,-18, 10,-18, line(INK, 10))
    cv.drawLine(-108,-18,-122,0, line(INK, 8)); cv.drawLine(108,-18,122,0, line(INK, 8))
    p = skia.Path(); p.moveTo(2,30); p.quadTo(20,56,-4,60); cv.drawPath(p, line(SKIN_D, 8))
    if mouth < .12:                       # confident smirk
        p = skia.Path(); p.moveTo(-38,92); p.quadTo(8,104,46,80); cv.drawPath(p, line(INK, 9))
    else:
        h = 10 + 38*mouth
        p = skia.Path(); p.moveTo(-38,88); p.quadTo(4,82,44,82); p.quadTo(8,88+h*1.7,-38,88); p.close()
        cv.drawPath(p, fill("6A2323")); cv.drawPath(p, line(INK, 7))
    cv.restore()
