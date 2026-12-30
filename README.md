# PARS İZCİ 8x8 KBRN – 1:72 3D baskı maketi

> **Baskı öncesi** · [Güncel parça ayarları ve 3MF dosyaları](BASKI.md). Aşağıdaki yön, destek veya kenarlık önerileri farklıysa güncel tabloyu kullanın.

> **Uyarı:** Resmi olmayan bir hobi maketidir. FNSS, MSB, Türk Silahlı Kuvvetleri veya başka bir kurumla bağlantısı yoktur.
> Ölçüler ve ayrıntılar kamuya açık sayfa ve fotoğraflardan çıkarılmıştır; teknik referans olarak kullanılmamalıdır.

FNSS **PARS İZCİ 8x8 KBRN keşif aracı**nın basılabilir maketi.

![3/4 görünüm](render_34.png)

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

![montaj kesitleri](render_montaj.png)

## Montaj sırası

Yapıştırılacaklar: teker takımları, üst gövde, kule, sensör direği ve anten pimleri. Kule D pimle oturduğu için dönmez, yapıştırılmazsa düşebilir. Stand yapıştırılmaz, araç yuvalara yalnız oturur.

1. Teker takımlarını alt tekneye yandan takın. D pim arkada kalır.
2. Üst gövdeyi alt teknenin pimlerine oturtun.
3. Kuleyi öne, sensör direğini arka sola takın.
4. İki anteni takın: biri ön sola, biri arka sağa.
5. Maketi standa oturtun. Dingil aralıkları eşit olmadığı için tekerler yuvalara yalnız tek yönde oturur.

![parçalar](render_parcalar.png)

## Dış ayrıntılar

- Ön: dike yakın, tavana kadar uzanan cam kafesleri, köşeyi dönen siyah far blokları, vinç tamburu, çeki mapaları, kaput kapakları.
- Yanlar: plaka ek yerleri ve cıvata sıraları, kapı menteşe ve tutamakları, basamaklar, siyah kollu aynalar.
- Tavan: kapaklar, menteşe ve kulplar, korkuluklar, sis havanları, kaldırma mapaları, anten tabanları.
- Silah istasyonu ve sensör direği: namlu ağzı, mühimmat kutusu kaburgaları, mercekler ve siperlik, taban cıvataları.
- Arka: sağda küçük kafesli pencereli kapı; ortada ve solda hidrolik kol, iki silindir, mafsallar, yuvarlak kapaklar ve körükler; sol üstte göz, köşelerde stoplar, altta çeki mapaları.
- Tekerler: sırt blokları, lameller ve orta oluk, yanak halkaları, jant cıvataları, ara şasedeki kol hatları.

| ![ön yakın plan](render_detay_on.png) | ![tavan yakın plan](render_detay_ust.png) |
|---|---|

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
