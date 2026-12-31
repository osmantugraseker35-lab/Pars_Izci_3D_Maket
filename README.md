[English](#english) · [Türkçe](#turkce)

![3/4 görünüm](render_34.png)

![montaj kesitleri](render_montaj.png)

![parçalar](render_parcalar.png)

| ![ön yakın plan](render_detay_on.png) | ![tavan yakın plan](render_detay_ust.png) |
|---|---|

<a id="english"></a>

# PARS İZCİ 8x8 CBRN – 1:72 3D-printable model

> **Before printing** · [Current per-part settings and 3MF files](BASKI.md). If the orientation, support or brim advice below differs, use the current table.

> **Warning:** This is an unofficial hobby model. It is not connected with FNSS, MSB, the Turkish Armed Forces or any other organisation.
> Dimensions and details were taken from public pages and photos; do not use it as a technical reference.

A printable model of the FNSS **PARS İZCİ 8x8 CBRN reconnaissance vehicle**.

## Source for it being in service

The vehicles entered the Land Forces inventory for the first time: [FNSS news, 5 February 2026](https://www.fnss.com.tr/tr/medya/haberler/pars-izci-88-kbrn-kesif-araclari-ilk-defa-kara-kuvvetleri-komutanligi-envanterine-girdi).

## Size (1:72)

The [FNSS brochure](https://www.fnss.com.tr/uploads/docs/IDEF%2023%20KATALOGLAR/1689149326_pars-izci-8x8-brosur-2023-tr.pdf) gives upper limits only: length under 9 m, width under 3 m, hull height under 2.5 m.
The model was taken as below to stay within these limits; these are not exact dimensions.

| | Assumed | Model |
|---|---|---|
| Length (hull) | 8.5 m | 118 mm (120.5 with winch; 122.7 in total including the rear rig) |
| Width (hull) | 2.95 m | 41 mm (47.4 with mirrors) |
| Hull height | 2.48 m | 34.5 mm |
| Highest point | | sensor 56.5 mm, antenna 66.5 mm |

Stand 140 x 70 mm. Wheel diameter (18.4 mm), axle positions, window, turret and roof layout were scaled from photos.

## Parts

| STL | Part | Print orientation | Colour |
|---|---|---|---|
| `1_alt_govde` | lower hull | underside on the bed | sand, camouflage |
| `2_teker_sol` | four left wheels and middle box | outer face on the bed, pins up | tyre black, rim sand |
| `3_teker_sag` | four right wheels | same | same |
| `4_ust_govde` | upper hull | underside on the bed | sand, green and dark brown patches |
| `5_kule` | weapon station (exterior) | base on the bed | khaki green |
| `6_sensor` | sensor mast | upright, pin on the bed | mast sand, head light beige |
| `7_anten_2adet` | antenna, **print 2** | flat face on the bed, lying down | black |
| `8_stand` | stand | underside on the bed | anthracite, lettering white |

## Printing

0.4 mm nozzle, 0.12–0.16 mm layers, 3 walls, 15% infill, no supports. For fine details print the outer wall slowly (20–30 mm/s).
Most details are 0.4 mm and up (window mesh, railings and posts about 0.4–0.6 mm). Some edges and tips are thinner and may not print in places.
On the wheel sets the chassis between the wheels prints as a bridge of about 10 mm.
The sensor mast has a small bed face (15 mm²); add a brim.
`renksiz_STL` is for single-colour printing. The camouflage exists only in the colour files (`renkli_OBJ`, `renkli_GLB`); on the print it is painted by hand.

## Joints

Clearance is 0.13 mm on each side, mouths are chamfered.

| Joint | Pin | Insertion | Thinnest wall |
|---|---|---|---|
| Left and right wheels – lower hull | D at the back, rectangle at the front | 4.5 mm | 1.4 mm |
| Upper hull – lower hull | D at the back, rectangle at the front | 4.5 mm | 5 mm and up |
| Turret – upper hull | D | 4.5 mm | 1.5 mm |
| Sensor – upper hull | square with clipped corner | 4.5 mm | 4.5 mm |
| Antennas – upper hull | square with clipped corner | 4 mm | 2.8 mm |

## Assembly order

Glue: wheel sets, upper hull, turret, sensor mast and antenna pins. The turret sits on a D pin so it does not rotate, and may fall off if not glued. The stand is not glued; the vehicle just sits in the sockets.

1. Fit the wheel sets to the lower hull from the side. The D pin goes at the back.
2. Seat the upper hull on the pins of the lower hull.
3. Fit the turret at the front and the sensor mast at the rear left.
4. Fit the two antennas: one front left, one rear right.
5. Seat the model on the stand. Because the axle spacing is uneven, the wheels sit in the sockets one way only.

## Exterior details

- Front: near-vertical window meshes reaching to the roof, black headlight blocks wrapping the corners, winch drum, towing eyes, hood hatches.
- Sides: plate seams and bolt rows, door hinges and handles, steps, mirrors with black arms.
- Roof: hatches, hinges and handles, railings, smoke launchers, lifting eyes, antenna bases.
- Weapon station and sensor mast: muzzle, ammunition box ribs, lenses and hood, base bolts.
- Rear: on the right a door with a small caged window; in the middle and left a hydraulic arm, two cylinders, joints, round hatches and bellows; an eye at top left, tail lights at the corners, towing eyes below.
- Wheels: tread blocks, sipes and centre groove, sidewall rings, rim bolts, arm lines on the middle chassis.

## Uncertainties

Only the outer shape of the rear rig was taken, simplified, from FNSS images; part sizes and positions are approximate. The parts on the rear face of the lower hull were not modelled.
The underside was left plain. The roof layout was estimated from angled photos. Camouflage patch positions do not match the real pattern exactly.
Deliberately left out: company logo, winch rope and cables, the underside of axles and shafts, tyre sidewall lettering.

## Files and regenerating

`pars_izci.py` (manifold3d, numpy, fontTools; Arial Bold from Windows for lettering) produces the STLs; `pars_izci_blender.py` produces the colour models, the `pars_izci.blend` file and the renders. `ortak.py` holds the joint, lettering, stand and export helpers.

```
python pars_izci.py
blender --background --factory-startup --python pars_izci_blender.py -- .
```

## Photo sources

Used for reference only, not in the repository: [images from the FNSS inventory entry news](https://www.fnss.com.tr/tr/medya/haberler/pars-izci-88-kbrn-kesif-araclari-ilk-defa-kara-kuvvetleri-komutanligi-envanterine-girdi) and FNSS PARS İZCİ 8x8 press images.

## License

Code is MIT (`LICENSE`), models and images are CC BY 4.0 (`LICENSE-MODELS`).

---

<a id="turkce"></a>

# PARS İZCİ 8x8 KBRN – 1:72 3D baskı maketi

> **Baskı öncesi** · [Güncel parça ayarları ve 3MF dosyaları](BASKI.md). Aşağıdaki yön, destek veya kenarlık önerileri farklıysa güncel tabloyu kullanın.

> **Uyarı:** Resmi olmayan bir hobi maketidir. FNSS, MSB, Türk Silahlı Kuvvetleri veya başka bir kurumla bağlantısı yoktur.
> Ölçüler ve ayrıntılar kamuya açık sayfa ve fotoğraflardan çıkarılmıştır; teknik referans olarak kullanılmamalıdır.

FNSS **PARS İZCİ 8x8 KBRN keşif aracı**nın basılabilir maketi.

## Hizmette olduğunun kaynağı

Araçlar Kara Kuvvetleri envanterine ilk kez girdi: [FNSS haberi, 5 Şubat 2026](https://www.fnss.com.tr/tr/medya/haberler/pars-izci-88-kbrn-kesif-araclari-ilk-defa-kara-kuvvetleri-komutanligi-envanterine-girdi).

## Ölçüler (1:72)

[FNSS broşürü](https://www.fnss.com.tr/uploads/docs/IDEF%2023%20KATALOGLAR/1689149326_pars-izci-8x8-brosur-2023-tr.pdf) yalnız üst sınır verir: boy 9 m'den, en 3 m'den, gövde yüksekliği 2,5 m'den az.
Maket bu sınırların içinde kalacak şekilde aşağıdaki gibi alındı; kesin ölçü değildir.

| | Kabul edilen | Maket |
|---|---|---|
| Boy (gövde) | 8,5 m | 118 mm (vinçle 120,5; arka düzenek dahil toplam 122,7) |
| En (gövde) | 2,95 m | 41 mm (aynalarla 47,4) |
| Gövde yüksekliği | 2,48 m | 34,5 mm |
| En yüksek nokta | | sensör 56,5 mm, anten 66,5 mm |

Stand 140 x 70 mm. Teker çapı (18,4 mm), dingil yerleri, cam, kule ve tavan yerleşimi fotoğraflardan oranlanmıştır.

## Parçalar

| STL | Parça | Baskı yönü | Renk |
|---|---|---|---|
| `1_alt_govde` | alt tekne | alt yüzü tablada | kum, kamuflaj |
| `2_teker_sol` | sol dört teker ve ara sandık | dış yüzü tablada, pimler yukarı | lastik siyah, jant kum |
| `3_teker_sag` | sağ dört teker | aynı | aynı |
| `4_ust_govde` | üst gövde | alt yüzü tablada | kum, yeşil ve koyu kahve leke |
| `5_kule` | silah istasyonu (dış görünüş) | tabanı tablada | haki yeşil |
| `6_sensor` | sensör direği | dik, pim tablada | direk kum, baş açık bej |
| `7_anten_2adet` | anten, **2 adet basın** | düz yüzü tablada, yatık | siyah |
| `8_stand` | stand | alt yüzü tablada | antrasit, yazı beyaz |

## Baskı

0,4 mm uç, 0,12–0,16 mm katman, 3 duvar, %15 dolgu, destek yok. İnce ayrıntılar için dış duvarı yavaş (20–30 mm/s) basın.
Ayrıntıların çoğu 0,4 mm ve üstüdür (cam kafesi, korkuluk ve dikmeler yaklaşık 0,4–0,6 mm). Bazı kenar ve uçlar daha incedir, yer yer basılmayabilir.
Teker takımlarında tekerler arasındaki şase yaklaşık 10 mm'lik köprüyle basılır.
Sensör direğinin tabla yüzü küçüktür (15 mm²); kenarlık (brim) ekleyin.
`renksiz_STL` tek renk baskı içindir. Kamuflaj yalnız renkli dosyalarda (`renkli_OBJ`, `renkli_GLB`) vardır, baskıda elle boyanır.

## Geçmeler

Her yanda boşluk 0,13 mm, ağızlar pahlı.

| Birleşme | Pim | Giriş | En ince cidar |
|---|---|---|---|
| Sol ve sağ tekerler – alt tekne | arkada D, önde dikdörtgen | 4,5 mm | 1,4 mm |
| Üst gövde – alt tekne | arkada D, önde dikdörtgen | 4,5 mm | 5 mm ve üstü |
| Kule – üst gövde | D | 4,5 mm | 1,5 mm |
| Sensör – üst gövde | kırık köşeli kare | 4,5 mm | 4,5 mm |
| Antenler – üst gövde | kırık köşeli kare | 4 mm | 2,8 mm |

## Montaj sırası

Yapıştırılacaklar: teker takımları, üst gövde, kule, sensör direği ve anten pimleri. Kule D pimle oturduğu için dönmez, yapıştırılmazsa düşebilir. Stand yapıştırılmaz, araç yuvalara yalnız oturur.

1. Teker takımlarını alt tekneye yandan takın. D pim arkada kalır.
2. Üst gövdeyi alt teknenin pimlerine oturtun.
3. Kuleyi öne, sensör direğini arka sola takın.
4. İki anteni takın: biri ön sola, biri arka sağa.
5. Maketi standa oturtun. Dingil aralıkları eşit olmadığı için tekerler yuvalara yalnız tek yönde oturur.

## Dış ayrıntılar

- Ön: dike yakın, tavana kadar uzanan cam kafesleri, köşeyi dönen siyah far blokları, vinç tamburu, çeki mapaları, kaput kapakları.
- Yanlar: plaka ek yerleri ve cıvata sıraları, kapı menteşe ve tutamakları, basamaklar, siyah kollu aynalar.
- Tavan: kapaklar, menteşe ve kulplar, korkuluklar, sis havanları, kaldırma mapaları, anten tabanları.
- Silah istasyonu ve sensör direği: namlu ağzı, mühimmat kutusu kaburgaları, mercekler ve siperlik, taban cıvataları.
- Arka: sağda küçük kafesli pencereli kapı; ortada ve solda hidrolik kol, iki silindir, mafsallar, yuvarlak kapaklar ve körükler; sol üstte göz, köşelerde stoplar, altta çeki mapaları.
- Tekerler: sırt blokları, lameller ve orta oluk, yanak halkaları, jant cıvataları, ara şasedeki kol hatları.

## Emin olunmayanlar

Arka düzeneğin yalnız dış biçimi FNSS görsellerinden sadeleştirilerek alındı; parça ölçüleri ve yerleri yaklaşıktır. Alt teknenin arka yüzündeki parçalar modellenmedi.
Alt yüz sade bırakıldı. Tavan yerleşimi eğik açılı fotoğraflardan tahmin edildi. Kamuflaj lekelerinin yeri gerçek desenle birebir değildir.
Bilerek konmayanlar: firma logosu, vinç halatı ve kablolar, aks ve şaftların alt görünüşü, lastik yanağı yazıları.

## Dosyalar ve yeniden üretme

`pars_izci.py` (manifold3d, numpy, fontTools; yazı için Windows'taki Arial Bold) STL'leri, `pars_izci_blender.py` renkli modelleri, `pars_izci.blend` dosyasını ve renderları üretir. `ortak.py` geçme, yazı, stand ve dışa aktarma yardımcılarıdır.

```
python pars_izci.py
blender --background --factory-startup --python pars_izci_blender.py -- .
```

## Fotoğraf kaynakları

Yalnız bakmak için kullanıldı, depoda yoktur: [FNSS envantere giriş haberi görselleri](https://www.fnss.com.tr/tr/medya/haberler/pars-izci-88-kbrn-kesif-araclari-ilk-defa-kara-kuvvetleri-komutanligi-envanterine-girdi) ve FNSS PARS İZCİ 8x8 basın görselleri.

## Lisans

Kod MIT (`LICENSE`), modeller ve görseller CC BY 4.0 (`LICENSE-MODELS`).
