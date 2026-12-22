"""FNSS PARS IZCI 8x8 KBRN kesif araci - 1:72 basilabilir maket.
FNSS brosurundeki olculer ust sinirdir: boy < 9 m, en < 3 m, govde yuksekligi < 2.5 m.
Maket 8.5 m x 2.95 m x 2.48 m alinmistir; teker capi, dingil arasi ve diger oranlar fotograflardan oranlama.
Koordinatlar mm. X: arkadan buruna, Y: sol (+Y), Z: yukari, z=0 yer.
"""
import os, sys
import numpy as np
from manifold3d import Manifold, CrossSection
from ortak import *

L, HW, ROOF = 118.0, 20.5, 34.5
ZU = 19.5                                # ust govde tabani
TW = 13.6                                # alt tekne yari genisligi
WR, WOUT, WIN = 9.2, HW - 0.3, 13.7      # teker
AKS = [13.0, 33.0, 61.0, 83.0]


def daire(u, v, r, n=72):
    return CrossSection.circle(r, n).translate([u, v])


# ------------------------------------------------------------ TEKERLEKLER (+Y kurulur)
def teker(x):
    """Tek teker: dis yuz |y| = WOUT."""
    lastik = daire(x, WR, WR, 96)
    for k in range(20):                                          # dis bloklari
        a = 2 * np.pi * k / 20
        lastik -= CrossSection.square([1.6, 0.9], True).rotate(np.degrees(a)).translate([x + WR * np.cos(a), WR + WR * np.sin(a)])
    t = c_xz(lastik, WIN, WOUT - 0.8) + hull(c_xz(lastik, WOUT - 0.81, WOUT - 0.8), c_xz(lastik.offset(-0.8, JT), WOUT - 0.01, WOUT))
    oluk = daire(x, WR, 5.5) - daire(x, WR, 4.8)
    for k in range(20):                                          # yanak dis uclari
        a = 2 * np.pi * (k + 0.5) / 20
        oluk += CrossSection.square([1.8, 0.55], True).rotate(np.degrees(a)).translate([x + 7.6 * np.cos(a), WR + 7.6 * np.sin(a)])
    oluk += daire(x, WR, 6.8) - daire(x, WR, 6.35)
    delik = daire(x + 2.7, WR, 0.7) + daire(x - 2.7, WR, 0.7) + (daire(x, WR, 1.7) - daire(x, WR, 1.2))
    for k in range(8):
        a = 2 * np.pi * (k + 0.5) / 8
        delik += daire(x + 3.9 * np.cos(a), WR + 3.9 * np.sin(a), 0.35, 24)
    t -= c_xz(oluk, WOUT - 0.6, WOUT + 1) + c_xz(delik, WOUT - 0.6, WOUT + 1)
    cevre = daire(x, WR, WR + 1, 96) - daire(x, WR, WR - 0.35, 96)
    t -= c_xz(cevre, (WIN + WOUT) / 2 - 0.9, (WIN + WOUT) / 2 - 0.3)              # lastik orta olugu
    lamel = CrossSection()
    for k in range(20):
        a = 2 * np.pi * (k + 0.5) / 20
        lamel += CrossSection.square([1.3, 0.5], True).rotate(np.degrees(a)).translate([x + WR * np.cos(a), WR + WR * np.sin(a)])
    t -= c_xz(lamel, (WIN + WOUT) / 2 - 0.3, WOUT + 1)
    jant = t ^ c_xz(daire(x, WR, 4.8), WOUT - 1.4, WOUT + 1)
    return t - jant, jant


lastikler, jantlar = zip(*[teker(x) for x in AKS])
ray = box(AKS[0], AKS[-1], WIN, WIN + 2.2, 6.0, 13.5)
sandik = box(42.0, 52.0, WIN + 2.1, WOUT, 12.0, 17.5)                      # 2. ve 3. dingil arasindaki sandik
sandik -= box(43.0, 51.0, WOUT - 0.4, WOUT + 1, 14.5, 15.0) + box(46.8, 47.3, WOUT - 0.4, WOUT + 1, 12.5, 14.0)
for a, b in zip(AKS[:-1], AKS[1:]):                                       # suspansiyon kolu hatlari
    for u0, u1 in ((a + 2.0, b - 2.0), (b - 2.0, a + 2.0)):
        ray -= c_xz(stroke([(u0, 7.2), (u1, 11.4)], 0.55), WIN + 1.9, WIN + 3)
tek_lastik, tek_jant = union(lastikler), union(jantlar)
tek_koyu = ray - tek_lastik - tek_jant
tek_sandik = sandik - tek_lastik - tek_jant - ray

J = []
D_TEK, K_TEK = d_sect(2.5, 1.7), r_sect(6.0, 4.2)
birim, birim_renk = {}, {}
for ad, s in (("teker_sol", 1), ("teker_sag", -1)):
    ayna = (lambda m: m) if s > 0 else (lambda m: m.mirror([0, 1, 0]))
    g = [yan_gecme(f"{ad}: arka D pim", ad, "alt_govde", D_TEK, 25.0, 11.0, TW, s),
         yan_gecme(f"{ad}: on kose pim", ad, "alt_govde", K_TEK, 70.0, 11.0, TW, s)]
    J += g
    pim = union(j.pin for j in g)
    birim[ad] = ayna(tek_lastik + tek_jant + tek_koyu + tek_sandik) + pim
    birim_renk[ad] = {"lastik": ayna(tek_lastik), "kum": ayna(tek_jant + tek_sandik), "koyu": ayna(tek_koyu) + pim}

# ------------------------------------------------------------ ALT TEKNE
alt = xz([[6, ZU], [6, 10], [9, 7], [94, 7], [94, ZU]], -TW, TW)
burun = xz([[93.5, 7], [96, 7], [108.5, ZU], [93.5, ZU]], -17.0, 17.0)
burun ^= c_yz(cs([(-11.5, 7), (11.5, 7), (17.0, 13.0), (17.0, ZU), (-17.0, ZU), (-17.0, 13.0)]), 80, 120)
burun -= (burun - burun.translate([-0.35, 0, 0])) ^ box(90, 112, -20, 20, 11.0, 11.6)     # yatay ek yeri
alt += burun
for s in (1, -1):                                                  # yan basamak ve tutamak
    basamak = hull(box(96.0, 108.0, s * 16.9, s * 17.0, 13.0, 18.6), box(97.0, 108.0, s * 16.9, s * 18.8, 15.5, 18.6))
    basamak -= box(99.0, 106.0, s * 18.1, s * 20, 16.5, 17.4)
    alt += basamak
for x in (20.0, 47.0, 72.0):                                       # alt tekne sac hatlari
    for s in (1, -1):
        alt -= box(x, x + 0.5, s * (TW - 0.35), s * (TW + 1), 13.5, ZU - 0.6)

# ------------------------------------------------------------ UST GOVDE
PLAN = [[0, -HW], [100, -HW], [L, -16.0], [L, 16.0], [100, HW], [0, HW]]
plan = xy(PLAN, -5, 90)
govde = xz([[0, ZU], [116.0, ZU], [L, ZU + 2], [L, 28.0], [109, 29.0], [104, ROOF], [0, ROOF]], -HW, HW) ^ plan


def yuzey_on(c, d0, d1):
    """Egik on cam yuzeyi: u = y, v = yuzey boyunca yukari, d = disa dogru."""
    n = float(np.hypot(5.0, 5.5))
    return c.extrude(d1 - d0).translate([0, 0, d0]).transform([[0, -5.0 / n, 5.5 / n, 109.0], [1, 0, 0, 0], [0, 5.5 / n, 5.0 / n, 29.0]])


cam, koyu, kirmizi, krem = [], [], [], []
ek, oyuk, sonra = [], [], []          # sonra: oyuklar acildiktan sonra eklenen kafes cubuklari

# on camlar ve tel kafesler
for y0, y1 in ((-15.0, -0.7), (0.7, 15.0)):
    pencere = rect(y0, 1.0, y1, 6.6)
    cer = pencere.offset(0.7, JT) - pencere
    ek.append(yuzey_on(cer, -0.1, 0.5))
    oyuk.append(yuzey_on(pencere, -0.6, 1.0))
    cam.append(yuzey_on(pencere, -1.0, -0.6))
    tel = CrossSection()
    for u in np.arange(y0 + 1.2, y1 - 0.6, 1.4):
        tel += rect(u, 0.8, u + 0.45, 6.8)
    for v in (2.4, 3.9, 5.2):
        tel += rect(y0 - 0.2, v, y1 + 0.2, v + 0.45)
    sonra.append(yuzey_on(tel, -0.65, -0.1))
# yan camlar ve kafesleri
for s in (1, -1):
    oyuk.append(box(88.0, 99.0, s * (HW - 0.6), s * (HW + 1), 27.0, 32.6))
    cam.append(box(88.0, 99.0, s * (HW - 1.0), s * (HW - 0.6), 27.0, 32.6))
    for x in np.arange(89.2, 98.5, 1.4):
        sonra.append(box(x, x + 0.45, s * (HW - 0.65), s * (HW - 0.1), 26.8, 32.8))
    for z in (28.5, 30.0, 31.3):
        sonra.append(box(87.8, 99.2, s * (HW - 0.65), s * (HW - 0.1), z, z + 0.45))


def yan(x0, x1, z0, z1, s, h=0.5, y=HW):
    """Yan duvara kabartma, alti 45 derece."""
    return hull(box(x0, x1, s * (y - 0.1), s * y, z0 - h, z1), box(x0, x1, s * (y - 0.1), s * (y + h), z0, z1))


def on(y0, y1, z0, z1, h=0.6, x=L):
    return hull(box(x - 2.2, x, y0, y1, z0 - h, z1), box(x - 0.1, x + h, y0, y1, z0, z1))


def arka(y0, y1, z0, z1, h=0.6):
    return hull(box(0, 0.1, y0, y1, z0 - h, z1), box(-h, 0.1, y0, y1, z0, z1))


# yan paneller: ek yerleri, civatalar, arka kapak, tutamak
for s in (1, -1):
    for x in (21.0, 43.0, 65.0, 84.0):
        oyuk.append(box(x, x + 0.5, s * (HW - 0.35), s * (HW + 1), ZU + 1.0, ROOF - 1.0))
    for x in np.arange(4.0, 83.0, 5.4):
        for z in (21.6, 32.4):
            ek.append(cylx(-0.1, 0.45, 0, 0, 0.45, 24).rotate([0, 0, s * 90]).translate([x, s * HW, z]))
    kapak = rect(5.0, 26.0, 11.0, 31.5)
    oyuk.append(c_xz(kapak - kapak.offset(-0.5, JT), s * (HW - 0.35), s * (HW + 1)))
    ek.append(yan(9.0, 9.6, 27.5, 30.0, s, 0.7))
    ek.append(yan(85.5, 86.3, 22.5, 32.0, s, 0.8))                 # kapi tutamagi

# on yuz: far kutulari, lambalar, vinc, plaka, ceki mapalari
for s in (1, -1):
    kut = on(*sorted((s * 8.6, s * 15.4)), 21.4, 27.0, 1.0)
    ek.append(kut)
    koyu.append(kut)
    koyu.append(box(108.5, L + 2.5, s * 13.0, s * 22.0, 21.4, 27.1))     # siyah blok yana doner
    for z in (22.9, 25.5):
        oyuk.append(cylx(L + 0.5, L + 2, s * 10.4, z, 1.0))
        krem.append(cylx(L + 0.2, L + 0.5, s * 10.4, z, 1.0))
    for z in (22.5, 23.7, 24.9):
        oyuk.append(box(L + 0.6, L + 2, *sorted((s * 12.0, s * 14.8)), z, z + 0.5))
    ek.append(on(*sorted((s * 6.0, s * 7.6)), 21.0, 23.8, 1.4) - cylx(L - 3, L + 3, s * 6.8, 22.4, 0.45))
# vinc
ek.append(box(L - 0.1, L + 1.1, -3.5, 3.5, 22.3, 23.8))
ek.append(on(-4.6, -3.4, 22.0, 25.5, 2.4) + on(3.4, 4.6, 22.0, 25.5, 2.4) + on(-3.5, 3.5, 22.0, 22.7, 2.2))
ek.append(cylx(-3.5, 3.5, 0, 0, 1.4).rotate([0, 0, 90]).translate([L + 1.1, 0, 23.8]))
for y in np.arange(-2.6, 2.7, 1.0):
    oyuk.append(box(L + 2.15, L + 3, y, y + 0.45, 23.0, 25.6))
ek.append(on(-8.0, -5.0, 25.6, 27.4, 0.5))
for y in np.arange(-14.0, 15.0, 4.0):
    ek.append(cylx(L - 0.1, L + 0.45, y, 27.55, 0.4, 24))

# burun ustu: kaput plakasi ve kapaklar
ek.append(xz([[110.0, 28.5], [116.5, 27.9], [116.5, 28.7], [110.0, 29.4]], -10.0, 10.0))
for y in (-13.0, 13.0):
    ek.append(cylz(113.0, y, 27.8, 29.4, 1.6, 1.4))
ek.append(box(101.5, 105.0, -2.0, 2.0, ROOF - 0.6, ROOF + 2.0))              # on cam ustu kamera
for y in (-0.8, 0.8):
    oyuk.append(cylx(104.4, 108, y, ROOF + 0.9, 0.55, 24))

# aynalar: siyah, kollu. Sagda tek uzun ayna; solda geride buyuk dikdortgen, onde kucuk ayna
def parca(x0, x1, s, y0, y1, z0, z1):
    return box(x0, x1, s * y0, s * y1, z0, z1)


aynalar = []
# sag
aynalar.append(hull(parca(104.0, 105.2, -1, 18.4, 19.2, 27.0, 27.6), parca(104.0, 105.2, -1, 20.6, 21.6, 29.6, 30.4)))
aynalar.append(hull(parca(104.0, 105.2, -1, 20.6, 21.6, 29.9, 30.2), parca(104.0, 105.4, -1, 20.4, 22.8, 32.0, 36.0),
                    parca(104.0, 105.4, -1, 20.9, 22.3, 36.0, 36.6)))
# sol buyuk
aynalar.append(hull(parca(99.6, 100.8, 1, 19.4, 20.2, 26.4, 27.0), parca(99.6, 100.8, 1, 22.0, 23.0, 29.6, 30.2)))
aynalar.append(parca(99.6, 100.8, 1, 19.6, 23.0, 36.4, 37.0) + parca(99.6, 100.8, 1, 19.6, 20.4, 33.5, 37.0))     # ust kol
aynalar.append(hull(parca(99.6, 100.8, 1, 22.0, 23.0, 29.8, 30.2), parca(99.6, 101.2, 1, 21.8, 24.6, 32.0, 37.0)))
# sol kucuk
aynalar.append(hull(parca(108.0, 109.2, 1, 17.0, 17.8, 27.4, 28.0), parca(108.0, 109.2, 1, 18.6, 19.6, 29.8, 30.4)))
aynalar.append(hull(parca(108.0, 109.2, 1, 18.6, 19.6, 30.0, 30.4), parca(108.0, 109.4, 1, 18.2, 20.8, 31.8, 33.4)))
ek += aynalar
koyu += aynalar

# arka yuz: kapi, izgara, plaka, kol, hidrolik kol ve silindirler, stoplar
kapi = rect(-8.0, 20.6, 8.0, 33.4)
oyuk.append(c_yz(kapi - kapi.offset(-0.5, JT), -1, 0.35))
oyuk.append(box(-1, 0.6, -2.6, 2.6, 29.2, 31.8))
for y in np.arange(-2.6, 2.3, 1.0):
    ek.append(box(0.1, 0.7, y + 0.5, y + 1.0, 29.0, 32.0))
ek.append(arka(-6.0, 1.0, 23.0, 26.4, 0.45))
ek.append(arka(-7.0, -6.3, 25.0, 28.0, 0.7))
ek.append(hull(arka(12.0, 14.4, 21.4, 22.2, 1.4), arka(9.0, 11.4, 32.0, 32.8, 1.4)))
for y in (6.0, 8.2):
    ek.append(hull(box(-0.1, 0.1, y - 0.8, y + 0.8, 20.4, 28.0), cylz(-0.7, y, 22.2, 28.0, 0.8, seg=32)))
    ek.append(hull(box(-0.1, 0.1, y - 0.45, y + 0.45, 27.0, 30.0), cylz(-0.7, y, 27.9, 30.0, 0.45, seg=24)))
for s in (1, -1):
    ek.append(arka(*sorted((s * 15.6, s * 19.4)), 26.0, 33.4, 0.8))
    for z in (27.2, 30.0):                                                   # iki duz stop lambasi
        kirmizi.append(c_yz(rect(min(s * 16.4, s * 18.6), z, max(s * 16.4, s * 18.6), z + 2.2), -2, -0.45))

# tavan
T = ROOF


def kutu(x0, x1, y0, y1, h=0.8):
    return box(x0, x1, y0, y1, T - 0.05, T + h)


for x in (20.0, 36.0):                                                       # arka kapaklar
    for y in (-8.0, 8.0):
        ek.append(CrossSection.square([11.0, 9.0], True).offset(-1.5, JT).offset(1.5, JoinType.Round, 2.0, 32)
                  .extrude(0.85).translate([x, y, T - 0.05]))
        ek.append(kutu(x - 4.6, x - 3.0, y - 2.0, y + 2.0, 1.4))
        ek.append(kutu(x + 2.0, x + 2.5, y - 1.2, y + 1.2, 1.7))
for x, y, r in ((55.0, 9.0, 5.0), (70.0, -10.0, 4.6)):                       # yuvarlak kapaklar
    k = cylz(x, y, T - 0.05, T + 1.3, r, r - 0.3, 72)
    k -= cylz(x, y, T + 0.9, T + 2, r - 0.8, seg=72) - cylz(x, y, T, T + 3, r - 1.3, seg=72)
    ek.append(k + kutu(x - r - 0.5, x - r + 0.9, y - 1.4, y + 1.4, 1.1) + kutu(x + r - 2.4, x + r - 1.9, y - 1.0, y + 1.0, 1.8))
# korkuluklar
for x0, x1, y in ((96.0, 103.0, 17.5), (96.0, 103.0, -17.5), (60.0, 72.0, 18.5), (40.0, 52.0, -18.5), (12.0, 20.0, 18.5)):
    ray_ = box(x0, x1, y - 0.35, y + 0.35, T - 0.05, T + 1.8)
    n = int((x1 - x0 - 0.8) // 2.6)                                        # dikmeli korkuluk, goz ustleri 45 derece
    ad = (x1 - x0 - 0.8) / n
    for k in range(n):
        a, b = x0 + 0.8 + k * ad, x0 + k * ad + ad
        ray_ -= xz([[a, T - 0.1], [b, T - 0.1], [b, T + 0.5], [b - 0.6, T + 1.1], [a + 0.6, T + 1.1], [a, T + 0.5]], -30, 30)
    ek.append(ray_)
# sis havani tupleri
for x0, y in ((27.0, 17.0), (44.0, 16.5)):
    for x in x0 + 2.5 * np.arange(4):
        ek.append(cylz(x, y, T - 0.05, T + 3.0, 0.95) - cylz(x, y, T + 2.2, T + 4, 0.5, seg=32))
    ek.append(kutu(x0 - 1.0, x0 + 8.5, y - 1.2, y + 1.2))
# orta direk (kafesli boru)
dx, dy = 28.0, -1.0
direk = cylz(dx, dy, T - 0.05, T + 10.0, 0.8, seg=32) + cylz(dx, dy, T - 0.05, T + 1.2, 2.0, 1.6, 32)
for z in (T + 3.0, T + 6.0, T + 9.4):
    direk += cylz(dx, dy, z - 0.7, z, 0.8, 1.5, 32) + cylz(dx, dy, z, z + 0.5, 1.5, seg=32)
ek.append(direk)
ek.append(kutu(44.0, 56.0, -17.0, -10.0, 2.2) - box(45.0, 55.0, -13.8, -13.3, T + 1.8, T + 4))     # tavan sandigi
ek.append(cylx(62.0, 75.0, 8.0, T + 1.4, 1.5) + kutu(62.5, 74.5, 6.9, 9.1, 1.2))                   # boru
for y in np.arange(-17.0, 18.0, 3.4):
    ek.append(cylz(2.5, y, T - 0.05, T + 0.45, 0.45, seg=24))

govde += union(ek)
govde -= union(oyuk)
govde += union(sonra)

# ------------------------------------------------------------ ince dis ayrintilar
def nok(x, y, z, s, r=0.38):
    return cylx(-0.1, 0.45, 0, 0, r, 16).rotate([0, 0, s * 90]).translate([x, y, z])


def tavan_civata(x, y, z=T):
    return cylz(x, y, z - 0.05, z + 0.45, 0.38, seg=16)


ince = []
for s in (1, -1):
    for x in np.arange(4.0, 99.0, 6.0):                                     # tavan kenar civatalari
        ince.append(tavan_civata(float(x), s * (HW - 0.9)))
    for x in (21.0, 43.0, 65.0, 84.0):                                       # plaka ek yeri civatalari
        for z in (24.0, 30.0):
            ince.append(nok(x + 1.4, s * HW, z, s))
    for x in np.arange(6.7, 25.0, 3.6):                                      # arka yan kapak civatalari
        ince += [nok(float(x), s * HW, 12.6 + ZU - 7.0, s), nok(float(x), s * HW, 30.0, s)]
    for z in (22.0, 28.6):                                                   # kapak menteseleri
        ince.append(yan(26.6, 28.0, z, z + 1.6, s, 0.7))
    for z0 in (23.0, 26.5):                                                  # yan tirmanma basamaklari
        ince.append(yan(90.0, 95.0, z0, z0 + 0.6, s, 0.8))
    for x in (8.0, 93.0):                                                    # kaldirma mapalari
        ince.append(box(x, x + 2.6, s * 17.6, s * 18.6, T - 0.05, T + 1.9) - box(x + 0.7, x + 1.9, -30, 30, T + 0.6, T + 1.3))
    # arka: stop cerceveleri, ceki halkalari, basamak
    cer = c_yz(cs([(s * 16.0, 26.8), (s * 19.0, 26.8), (s * 19.0, 32.6), (s * 16.0, 32.6)][::s]), -1.25, -0.75)
    cer -= c_yz(cs([(s * 16.4, 27.2), (s * 18.6, 27.2), (s * 18.6, 32.2), (s * 16.4, 32.2)][::s]), -3, 0)
    ince.append(cer)
    ince.append(arka(*sorted((s * 10.0, s * 13.0)), 20.8, 23.0, 1.2) - cylz(-0.45, s * 11.5, 19, 30, 0.3, seg=24))
    for z in np.arange(22.0, 34.0, 2.6):
        ince.append(arka(s * 14.6 - 0.35, s * 14.6 + 0.35, float(z), float(z) + 0.6, 0.45))
for y in (-7.0, 7.0):
    for z in (22.0, 32.0):                                                   # arka kapi menteseleri
        ince.append(arka(y - 1.2, y + 1.2, z, z + 1.0, 0.8))
for y in np.arange(-9.0, 9.5, 3.0):
    y0, y1 = float(y) - 0.35, float(y) + 0.35                              # kapi olugunun dibine degen civata
    ince.append(hull(box(-0.01, 0.36, y0, y1, 32.75, 33.8), box(-0.45, 0.36, y0, y1, 33.2, 33.8)))
# tavan: kapak civatalari, tutamaklar, periskoplar, anten tabanlari
for x in (20.0, 36.0):
    for y in (-8.0, 8.0):
        for dx in (-4.3, 0.0, 4.3):
            for dy in (-3.4, 3.4):
                ince.append(tavan_civata(x + dx, y + dy, T + 0.8))
        ince.append(box(x + 0.2, x + 0.8, y - 2.0, y + 2.0, T + 0.7, T + 1.6))
for x, y, r in ((55.0, 9.0, 5.0), (70.0, -10.0, 4.6)):
    for k in range(8):
        a = 2 * np.pi * (k + 0.5) / 8
        ince.append(tavan_civata(x + (r - 0.6) * np.cos(a), y + (r - 0.6) * np.sin(a), T + 1.2))
for x, y in ((67.0, 16.0), (9.0, -16.0)):
    ince.append(cylz(x, y, T - 0.05, T + 0.5, 2.7, seg=48) - cylz(x, y, T - 1, T + 2, 2.0, seg=48))
govde += union(ince)

# ------------------------------------------------------------ KULE (uzaktan komutali silah istasyonu, dis kutle)
KX, KY = 86.0, -4.0
D_KULE = d_sect(3.0, 1.9).rotate(90)
jk = dik_gecme("kule: D pim", "kule", "ust_govde", D_KULE, KX, KY, ROOF)
J.append(jk)
govde += jk.pin
T = ROOF
kule = cylz(KX, KY, T, T + 2.2, 7.4, seg=96) - (cylz(KX, KY, T + 1.0, T + 1.5, 9, seg=96) - cylz(KX, KY, T, T + 3, 6.9, seg=96))
kule += hull(box(KX - 4.5, KX + 4.7, KY - 5.2, KY + 5.2, T + 2.1, T + 2.2), box(KX - 5.0, KX + 5.0, KY - 4.4, KY + 4.4, T + 5.4, T + 6.4))
for s in (1, -1):                                                            # yan yanaklar
    y0, y1 = sorted((KY + s * 4.0, KY + s * 5.8))
    kule += xz([[KX - 4.5, T + 2.1], [KX + 3.0, T + 2.1], [KX + 3.6, T + 9.0], [KX + 1.0, T + 12.5], [KX - 2.5, T + 12.5], [KX - 4.5, T + 9.0]], y0, y1)
    yk = KY + s * 5.8
    for x, z in ((KX - 2.5, T + 4.0), (KX + 1.0, T + 8.0), (KX - 2.0, T + 10.0)):
        kule += hull(box(x, x + 1.0, yk - 0.1 * s, yk, z - 0.5, z + 0.6), box(x, x + 1.0, yk, yk + 0.45 * s, z, z + 0.6))
kule += hull(box(KX - 4.0, KX + 1.5, KY + 5.7, KY + 5.8, T + 3.0, T + 9.5), box(KX - 4.0, KX + 1.5, KY + 5.8, KY + 8.6, T + 5.8, T + 9.5))
kule += box(KX - 2.5, KX + 2.5, KY - 4.1, KY + 4.1, T + 6.3, T + 9.4)        # besik ve optik
kule += hull(box(KX - 2.0, KX + 1.0, KY - 3.1, KY + 0.5, T + 8.9, T + 9.0), box(KX - 2.0, KX + 3.2, KY - 3.1, KY + 0.5, T + 10.0, T + 11.6))
kule += hull(box(KX + 2.0, KX + 2.5, KY + 0.6, KY + 2.2, T + 4.0, T + 8.3), box(KX + 2.0, KX + 4.5, KY + 0.6, KY + 2.2, T + 6.5, T + 8.3))
kule += xz([[KX + 4.0, T + 6.5], [KX + 6.8, T + 7.6], [KX + 6.8, T + 8.3], [KX + 4.0, T + 8.3]], KY + 1.0, KY + 1.8)     # kisa namlu, alti egimli
kule += box(KX - 1.0, KX + 0.2, KY - 5.6, KY - 4.4, T + 12.0, T + 13.6)
kule += cylx(KX + 6.1, KX + 6.9, KY + 1.4, T + 7.95, 0.75, 24) ^ box(KX, KX + 9, KY - 9, KY + 9, T + 7.4, T + 9)   # namlu agzi
for k in range(12):                                                          # taban civatalari
    a = 2 * np.pi * (k + 0.5) / 12
    kule += cylz(KX + 6.2 * np.cos(a), KY + 6.2 * np.sin(a), T + 2.0, T + 2.65, 0.36, seg=16)
for x in np.arange(KX - 3.2, KX + 0.8, 1.2):                                 # muhimmat kutusu kaburgalari
    kule += box(x, x + 0.5, KY + 8.5, KY + 9.0, T + 5.9, T + 9.5)
for x in (KX + 0.6, KX + 1.9):
    kule += cylz(x, KY + 2.8, T + 9.3, T + 9.85, 0.36, seg=16)
kule += box(KX - 2.5, KX - 0.5, KY + 1.0, KY + 3.6, T + 9.3, T + 10.4)
kule_cam = kule ^ (cylx(KX + 2.6, KX + 4, KY - 2.0, T + 10.7, 0.8) + cylx(KX + 2.0, KX + 3, KY - 1.0, T + 7.2, 0.7))
kule -= jk.yuva

# ------------------------------------------------------------ SENSOR DIREGI (arka sol)
SX, SY = 7.0, 13.5
kesit = cs([(-2, -2), (2, -2), (2, 0.6), (0.6, 2), (-2, 2)])                  # kirik koseli kare
sen_pim = kesit.extrude(4.5).translate([SX, SY, T - 4.5])
sen_yuva = socket(kesit, 4.9, 0.3).mirror([0, 0, 1]).translate([SX, SY, T])
govde -= sen_yuva
s_direk = cylz(SX, SY, T, T + 2.0, 3.0, seg=64) + cylz(SX, SY, T + 1.9, T + 13.0, 1.7, seg=48)
s_kafes = cylz(SX, SY, T + 7.6, T + 9.8, 1.7, 3.9, 64) + cylz(SX, SY, T + 9.7, T + 13.0, 3.9, seg=64)
kanal = cylz(SX, SY, T + 10.6, T + 12.2, 5, seg=64) - cylz(SX, SY, T + 10, T + 13, 3.0, seg=64)
dikme = union(box(-0.3, 0.3, -4, 4, T + 10, T + 13).rotate([0, 0, a]).translate([SX, SY, 0]) for a in range(0, 180, 30))
s_kafes -= kanal - dikme
s_direk += cylz(SX, SY, T + 12.9, T + 15.0, 2.2, seg=48)
kafa = hull(box(SX - 1.8, SX + 1.8, SY - 1.8, SY + 1.8, T + 14.8, T + 15.0), box(SX - 3.0, SX + 3.0, SY - 3.2, SY + 3.2, T + 16.4, T + 21.0))
kafa += box(SX - 2.0, SX + 2.0, SY - 2.6, SY + 2.6, T + 20.9, T + 22.0)
kafa += hull(box(SX - 1.0, SX + 1.0, SY - 3.2, SY - 3.0, T + 16.6, T + 19.6), box(SX - 1.0, SX + 1.0, SY - 4.2, SY - 3.0, T + 17.8, T + 19.6))
for z in (T + 18.0, T + 19.2, T + 20.4):
    kafa -= box(SX - 3.5, SX - 2.5, SY - 2.6, SY + 2.6, z, z + 0.5)
for k in range(8):                                                           # taban flansi civatalari
    a = 2 * np.pi * (k + 0.5) / 8
    s_direk += cylz(SX + 2.4 * np.cos(a), SY + 2.4 * np.sin(a), T + 1.9, T + 2.45, 0.36, seg=16)
kafa += hull(box(SX + 2.9, SX + 3.0, SY - 2.6, SY + 2.6, T + 20.0, T + 20.2), box(SX + 2.9, SX + 3.7, SY - 2.6, SY + 2.6, T + 20.8, T + 21.0))  # siperlik
for y in (SY - 2.4, SY + 2.4):
    for z in (T + 17.0, T + 20.2):
        kafa += cylx(SX + 2.7, SX + 3.35, y, z, 0.36, 16)
s_cam = kafa ^ (cylx(SX + 2.4, SX + 4, SY - 1.3, T + 18.6, 1.2) + cylx(SX + 2.4, SX + 4, SY + 1.6, T + 18.0, 0.8))
sensor = s_direk + s_kafes + kafa + sen_pim
J.append(Joint("sensor: kirik koseli pim", "sensor", "ust_govde", sen_pim, sen_yuva, (0, 0, 1), 4.5))

# antenler
antenler = {}
for ad, x, y in (("anten_on", 67.0, 16.0), ("anten_arka", 9.0, -16.0)):
    a, pin, yuva = anten(x, y, ROOF, 32.0)
    antenler[ad] = a
    J.append(Joint(f"{ad}: kirik koseli pim", ad, "ust_govde", pin, yuva, (0, 0, 1), 4.0))
    govde -= yuva

# govde -> alt tekne gecmeleri
D_GOV, K_GOV = d_sect(3.0, 1.8).rotate(90), r_sect(5.0, 8.0)
g = [dik_gecme("ust_govde: arka D pim", "ust_govde", "alt_govde", D_GOV, 22.0, 0, ZU),
     dik_gecme("ust_govde: on kose pim", "ust_govde", "alt_govde", K_GOV, 80.0, 0, ZU)]
J += g
for j in g:
    alt += j.pin
    govde -= j.yuva
for j in J:
    if j.es == "alt_govde" and j.parca.startswith("teker"):
        alt -= j.yuva


# ------------------------------------------------------------ boya (yalniz renk; baski geometrisini degistirmez)
def serit(x0, en, faz, egim):
    z = np.linspace(8, 62, 40)
    orta = x0 + 2.2 * np.sin(z / 3.6 + faz) + egim * (z - 27)
    yari = en / 2 * (0.75 + 0.45 * np.sin(z / 5.3 + 2 * faz))
    nok = [[float(a), float(b)] for a, b in zip(orta - yari, z)] + [[float(a), float(b)] for a, b in zip((orta + yari)[::-1], z[::-1])]
    return xz(nok, -40, 40)


yesil = union(serit(*a) for a in ((15, 5.5, 0.4, 0.25), (40, 4.5, 2.1, -0.2), (68, 6.0, 1.0, 0.3), (99, 7.0, 3.0, -0.25)))
kahve = union(serit(*a) for a in ((28, 4.0, 3.6, -0.3), (54, 5.0, 5.0, 0.2), (83, 3.5, 0.2, -0.15), (113, 4.0, 2.0, 0.2)))


def tavan_serit(x0, en, faz):
    y = np.linspace(-23, 23, 40)
    orta = x0 + 3.0 * np.sin(y / 4.5 + faz) + 0.25 * y
    nok = [[float(a), float(b)] for a, b in zip(orta - en / 2, y)] + [[float(a), float(b)] for a, b in zip((orta + en / 2)[::-1], y[::-1])]
    return xy(nok, ROOF - 0.05, ROOF + 3.5)


tavan = box(-5, 103, -HW + 0.05, HW - 0.05, ROOF - 0.05, ROOF + 3.5)
yesil = (yesil - tavan) + union(tavan_serit(*a) for a in ((18, 6.0, 0.5), (50, 5.0, 2.4), (90, 6.0, 4.0)))
kahve = (kahve - tavan) + union(tavan_serit(*a) for a in ((34, 4.5, 1.6), (72, 4.0, 3.3)))
kahve -= yesil


def boya(m, ozel=()):
    """m'yi renk katmanlarina boler. ozel: [(renk, hacim)] once ayrilir."""
    out, kalan = {}, m
    for renk, hacim in ozel:
        p = kalan ^ hacim
        out[renk] = p
        kalan -= p
    out["kamyesil"] = kalan ^ yesil
    out["kamkoyu"] = kalan ^ kahve
    out["kum"] = kalan - yesil - kahve
    return out


ust_renk = boya(govde, [("cam", union(cam)), ("krem", union(krem)), ("koyu", union(koyu)), ("kirmizi", union(kirmizi))])
alt_renk = boya(alt)

# ------------------------------------------------------------ parcalar
PARCALAR = {
    "alt_govde": (alt, alt_renk),
    "teker_sol": (birim["teker_sol"], birim_renk["teker_sol"]),
    "teker_sag": (birim["teker_sag"], birim_renk["teker_sag"]),
    "ust_govde": (govde, ust_renk),
    "kule": (kule, {"koyuyesil": kule - kule_cam, "cam": kule_cam}),
    "sensor": (sensor, {"kum": s_direk - s_kafes - kafa, "koyu": (s_kafes - kafa) + sen_pim, "krem": kafa - s_cam, "cam": s_cam}),
    "anten_on": (antenler["anten_on"], {"koyu": antenler["anten_on"]}),
    "anten_arka": (antenler["anten_arka"], {"koyu": antenler["anten_arka"]}),
}
SIRA = list(PARCALAR)
STL = {"1_alt_govde": (alt, DIK), "2_teker_sol": (birim["teker_sol"], YATIK(1)), "3_teker_sag": (birim["teker_sag"], YATIK(-1)),
       "4_ust_govde": (govde, DIK), "5_kule": (kule, DIK), "6_sensor": (sensor, DIK), "7_anten_2adet": (antenler["anten_on"], ANTEN_YAT)}

# ------------------------------------------------------------ stand
CUKUR, KAL = 1.0, 5.0
levha, kab = stand_levha(-10.0, 130.0, -38.0, 32.0, CUKUR, KAL, "PARS İZCİ")
for x in AKS:
    for s in (1, -1):
        levha -= cylx(-4, 4, 0, 0, WR + 0.25, 96).rotate([0, 0, 90]).translate([x, s * (WIN + WOUT) / 2, WR]) \
            ^ box(x - 12, x + 12, s * (WIN - 0.25), s * (WOUT + 0.25), -5, 20)
STL["8_stand"] = (levha + kab, DIK)


def ters():
    def don(m, x, y):
        return m.translate([-x, -y, 0]).rotate([0, 0, 180]).translate([x, y, 0])
    return [("ust govde on-arka ters", don(govde, 51.0, 0), ["alt_govde"]),
            ("sol teker saga", don(birim["teker_sol"], 48.0, 0), ["alt_govde"]),
            ("sag teker sola", don(birim["teker_sag"], 48.0, 0), ["alt_govde"]),
            ("kule ters", don(kule, KX, KY), ["ust_govde"]),
            ("sensor ters", don(sensor, SX, SY), ["ust_govde"]),
            ("anten ters", don(antenler["anten_on"], 67.0, 16.0), ["ust_govde"])]


M = {"ad": "pars_izci", "parcalar": PARCALAR, "stl": STL, "stand_renk": {"stand": levha, "beyaz": kab}, "stand_alt": CUKUR - KAL - 0.02,
     "merkez": [59, 0, 24],
     "explode": {"alt_govde": [0, 0, 0], "teker_sol": [0, 30, 0], "teker_sag": [0, -30, 0], "ust_govde": [0, 0, 30],
                 "kule": [6, 0, 48], "sensor": [-8, 0, 48], "anten_on": [0, 0, 50], "anten_arka": [-4, 0, 50]},
     "shots": [["render_34.png", [330, 240, 160], [57, 0, 30], 80, 0, [1600, 1000], 1, 0],
               ["render_yan.png", [59, 600, 34], [59, 0, 34], 0, 140, [1800, 900], 0, 0],
               ["render_on.png", [500, 40, 60], [59, 0, 34], 145, 0, [1400, 1100], 1, 0],
               ["render_arka.png", [-240, 150, 130], [57, 0, 30], 76, 0, [1600, 1000], 1, 0],
               ["render_ust.png", [59, 0, 600], [59, 0, 0], 0, 140, [1600, 800], 0, 0],
               ["render_stand.png", [300, -260, 180], [59, -4, 26], 72, 0, [1600, 1100], 1, 1],
               ["render_detay_on.png", [245, 100, 85], [103, 3, 28], 95, 0, [1600, 1100], 1, 0],
               ["render_detay_ust.png", [175, -105, 150], [72, -2, 38], 80, 0, [1600, 1100], 1, 0]],
     "parcalar_cam": [[340, -330, 290], [59, 0, 40], 66],
     "kesitler": [(["alt_govde", "ust_govde"], box(-20, 140, 0, 60, -5, ROOF), 0, [0, 0, 0]),
                  (["ust_govde", "kule"], box(76, 98, KY, 60, 22, 80), 0, [60, 0, 0]),
                  (["alt_govde", "teker_sol", "teker_sag", "ust_govde"], box(25, 31, -40, 40, -5, ZU + 8), 90, [190, 0, 0]),
                  (["ust_govde", "sensor"], box(0, 15, SY, 40, 24, 90), 0, [212, 0, 0]),
                  (["ust_govde", "anten_on"], box(62, 72, 16, 40, 24, 90), 0, [178, 0, 0])],
     "montaj_cam": [[127, -700, 30], [127, 0, 30], 275]}

if __name__ == "__main__":
    yaz(os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(__file__)), M)
