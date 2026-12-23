![Engineerr — Demir Sürmeli](docs/engineerr.svg)

[Kurulum](#kurulum) · [Örnek dosyalar](#örnek-dosyalar) · [Çok renkli 3MF](#çok-renkli-3mf) · [English](README.md) · [MIT](LICENSE)

# Yapay zekâ ile endüstriyel tasarım

Engineerr, ölçülerden yola çıkarak mekanik parçalar, montajlar ve serbest biçimli 3D modeller oluşturmak için geliştirilmiş açık kaynaklı bir skill. Yapay zekâya parçanın nasıl modelleneceğini, hangi ölçülerin korunacağını ve çıkan dosyaların nasıl denetleneceğini anlatır. Birlikte gelen Python araçlarıyla **STEP, STL, 3MF, OBJ ve GLB** dosyaları üretebilirsin.

![Dört parçalı kontrol düğmesinin solda takılı, sağda parçaları ayrılmış hâli.](docs/dial.jpg)

**01 / Dial** · 88 × 80 × 33,35 mm · Dört katı parça · Dört renk<br>
[3MF dosyasını indir](https://github.com/demirsrmli/engineerr/raw/refs/heads/main/examples/dial.3mf) · [Tüm formatları indir](https://github.com/demirsrmli/engineerr/raw/refs/heads/main/examples/dial.zip) · [Modelin kaynak kodu](skills/engineerr/scripts/models.py)

Düğmenin mili 12 mm, iç deliği 12,6 mm çapında. Aradaki 0,6 mm fark, mil tam ortadayken her yanda 0,3 mm boşluk bırakıyor. Her yanda 0,6 mm boşluk isteseydin delik çapının 13,2 mm olması gerekirdi.

Engineerr bu ayrımı kaydetmeyi, parçaların birbirine girip girmediğini kontrol etmeyi ve gerekiyorsa küçük bir deneme parçası hazırlamayı önerir. Yukarıdaki iki görüntü de aynı GLB dosyasından üretildi. Sağdaki görünümde parçalar, montaj sırası görülsün diye birbirinden uzaklaştırıldı.

## Kurulum

Node.js kuruluysa proje klasöründe [Skills CLI](https://github.com/vercel-labs/skills) ile kurabilirsin.

```sh
npx skills add demirsrmli/engineerr --skill engineerr
```

Codex’e elle kurmak için [skills/engineerr](skills/engineerr) klasörünü tüm içeriğiyle birlikte projendeki `.agents/skills/engineerr/` konumuna kopyala.

**Bilgisayarında model üretmek için** Python araçlarının bağımlılıklarını ayrıca kur. Aşağıdaki örnekler Python 3.12 ile denendi.

```sh
git clone https://github.com/demirsrmli/engineerr.git
cd engineerr
python -m venv .venv
```

Sanal ortamı PowerShell’de `.venv\Scripts\Activate.ps1`, Bash’te `source .venv/bin/activate` ile etkinleştir. Ardından şu komutları çalıştır.

```sh
python -m pip install -r skills/engineerr/scripts/requirements.txt
python skills/engineerr/scripts/models.py dial build/dial
```

Dosyaları `build/dial` klasöründe bulabilirsin. `report.json` dosyasında her parçanın rengi, üçgen sayısı, sınır koordinatları ve hacmi yer alır. Her denemede yeni bir hedef klasör seç. Araç mevcut klasörün üzerine yazmaz.

## Örnek istekler

### Mekanik parça

> $engineerr ile 64 × 38 × 5 mm bir bağlantı plakası tasarla. Dış köşeler R4 olsun. Merkezleri 50 × 24 mm dikdörtgen oluşturacak biçimde dört adet Ø4,5 mm boydan boya delik aç. Ortaya uçtan uca 18 mm uzunluğunda, 6 mm genişliğinde yatay oval kanal ekle. Kaynak kodunu, STEP, 3MF ve GLB dosyalarını ver. Çıktıları yeniden açıp delik aralıklarını ölç.

### Elektronik kutusu

> $engineerr ile verdiğim devre kartına iki parçalı bir kutu tasarla. USB soketinin etrafında fiş için yer bırak. Vida başlarını ve tornavidanın izleyeceği yolu kesitte göster. Kartın ölçülerinden hangilerinin eksik olduğunu belirt. Kapağı ve gövdeyi ayrı STL, montajı STEP olarak ver.

### Serbest biçimli model

> $engineerr ile sekiz dilimli, 105 mm yüksekliğinde ve 30 derece burulan bir kalemlik tasarla. Ağız açık, taban kapalı olsun. STL ve turuncu GLB dosyalarını ver. En dar duvar kesitini nasıl kontrol ettiğini de açıkla.

## Örnek dosyalar

ZIP paketlerine modellerin yanı sıra ölçüm raporu ve lisans dosyası da dahil. Modeli değiştirmek için [models.py](skills/engineerr/scripts/models.py) veya [fit.py](skills/engineerr/scripts/fit.py) dosyasını düzenleyebilirsin.

| Model | Doğrudan indir | Tam paket |
| --- | --- | --- |
| **01 / Dial** · Kontrol düğmesi | [4 renkli 3MF](https://github.com/demirsrmli/engineerr/raw/refs/heads/main/examples/dial.3mf) | [STEP, 4 STL, 3MF, OBJ + MTL, GLB ve parça listesi](https://github.com/demirsrmli/engineerr/raw/refs/heads/main/examples/dial.zip) |
| **02 / Swatch** · Renk numunesi | [8 renkli 3MF](https://github.com/demirsrmli/engineerr/raw/refs/heads/main/examples/swatch.3mf) | [STEP, 8 STL, 3MF, OBJ + MTL ve GLB](https://github.com/demirsrmli/engineerr/raw/refs/heads/main/examples/swatch.zip) |
| **03 / Helix** · Burgulu kalemlik | [3MF](https://github.com/demirsrmli/engineerr/raw/refs/heads/main/examples/helix.3mf) | [STL, 3MF, OBJ + MTL ve GLB](https://github.com/demirsrmli/engineerr/raw/refs/heads/main/examples/helix.zip) |
| **04 / Fit** · Geçme testi | [3MF](https://github.com/demirsrmli/engineerr/raw/refs/heads/main/examples/fit.3mf) | [STEP, 2 STL, 3MF ve CSV ölçü tablosu](https://github.com/demirsrmli/engineerr/raw/refs/heads/main/examples/fit.zip) |

### 01 / Düğmenin parçaları

| Parça | Ayrıntı |
| --- | --- |
| Gövde | 72 × 64 mm delik düzeni, dört Ø4,5 mm delik ve Ø8 × 3,2 mm silindirik havşa |
| Bilezik | 54 mm dış çap, 27,6 mm iç çap ve 3 mm yükseklik |
| Tutamak | 36 oluk, kör delik ve gösterge yuvası |
| Gösterge | Her yanda nominal 0,2 mm boşluk bırakan turuncu parça |

Bu model bir geçme denemesidir. Bilezik ve göstergeyi sabitleyen bir mekanizma yok. Parçaları ayrı ayrı basıp birleştir. STL dosyalarında montaj konumları korunduğundan bazı parçalar tablanın üzerinde havada görünebilir. Ayrı basarken her birini uygun yüzeyi üzerine yerleştir. Tutamağın alt çıkıntısını ve kör deliğini destek ihtiyacı açısından incele.

### 02 / Renk numunesi ve 03 / Kalemlik

| Swatch · 92 × 32 × 4,4 mm | Helix · 94 mm yükseklik |
| --- | --- |
| ![Koyu bir taban üzerindeki yedi farklı renkli parça.](docs/swatch.jpg) | ![Ağzı açık, turuncu, on iki dilimli burgulu kalemlik.](docs/helix.jpg) |
| Yedi renkli parça tabana 2 mm yüksekliğinde temas eder. Dilimleyicide sekiz bölgenin hizasını kontrol edebilirsin. | On iki dilim tabandan ağza kadar 42 derece döner. İç ve dış duvarlar ağız kenarında birleşir. |

Kalemlik doğrudan üçgen ağ olarak oluşturulur. İç profil yarıçap boyunca 3,2 mm içeri alınmıştır. Eğik yüzeylerde duvara dik ölçülen kalınlık değişebilir. Bu örnekte STEP bulunmuyor.

### 04 / Geçme testi

![Soldaki çentikten başlayarak 12,2 ile 13 mm arasında beş delik. Ortadaki delikte 12 mm çaplı deneme mili gösteriliyor.](docs/fit.svg)

Soldaki çentik ilk deliği gösterir. Çizimde mil ortadaki deliğe oturuyor. Baskı dosyasında ise mil, plakanın yanında durur. Son üründe kullanacağın malzemeyi, baskı yönünü ve ayarları denemede de kullan. Parça gerçek bir metal mile takılacaksa o mili de dene.

```sh
python skills/engineerr/scripts/fit.py build/fit --diameter 12 --gaps 0.2 0.4 0.6 0.8 1.0
```

Buradaki boşluklar çap farkını ifade eder. Delikleri çentikten başlayarak sırayla dene. Baskıdan sonra ölçtüğün değerleri ve hangi deliğin istediğin gibi oturduğunu kaydet.

## Çok renkli 3MF

İlk renk tabana, diğerleri sırayla üzerindeki parçalara uygulanır. Dört renkli bir numune için şu komutu kullan.

```sh
python skills/engineerr/scripts/models.py swatch build/four --colors "#202831" "#F0E9D4" "#FF5025" "#449F92" --formats 3mf stl
```

Sekiz renkli örneği varsayılan paletle oluşturabilirsin.

```sh
python skills/engineerr/scripts/models.py swatch build/eight
```

Araç, [3MF renk uzantısını](https://github.com/3MFConsortium/spec_materials) kullanır. Her parçaya bir renk atanır. Aynı rengi birçok parçada kullanabilirsin. Kodda dört renk sınırı yok. Aynı baskıda kaç renk kullanabileceğini yazıcın, dilimleyicin ve yüklü filamentler belirler.

**Dilimleyicide her parçanın filamentini kontrol et.** Renk bilgisi fiziksel filament yuvasını seçmez. Dilimleyici renkleri okumazsa STL’leri tek nesnenin hizalı parçaları olarak birlikte içe aktar. Filamentleri parça adlarına göre eşleştir. Sekiz renkli örnekte üstteki yedi parça aynı katmanları paylaştığı için yalnızca belirli yüksekliklerde filament değiştirerek bu dağılımı elde edemezsin.

### Kendi dosyalarını renklendir

Her renk bölgesi için aynı koordinat sisteminde bir kapalı STL veya tek katı içeren STEP dosyası hazırla. Dosyaların yanına [örnekteki gibi](skills/engineerr/references/tools.md#pack-existing-models) bir `parts.json` koy. Dial paketini `dial/` klasörüne çıkardıysan içindeki hazır listeyi de kullanabilirsin.

```sh
python skills/engineerr/scripts/pack.py dial/parts.json build/recolored --formats 3mf glb obj
```

Tek parça STL’nin farklı bölgelerine ayrı renkler vermek için önce modeli bu bölgelere ayırman gerekir.

## Hangi formatı seçmelisin?

| Format | Kullanım |
| --- | --- |
| STEP | Katı model alışverişi. Parametreleri değiştirebilmek için Python kaynağını da sakla. |
| STL | Tek tek baskı parçaları. Ölçüler mm kabul edilir, renk taşınmaz. |
| 3MF | Hizalı parçalar ve renkler. Yazıcı profili veya G-code içermez. |
| OBJ + MTL | Ağ ve malzeme aktarımı. İki dosyayı aynı klasörde tut. |
| GLB | Metre biriminde, Y ekseni yukarı bakan, renkli ve sabit 3D önizleme. |

## Eskizden CAD ve ön dayanım analizi

- Ölçülendirilmiş çizimleri düzenlenebilir CAD kaynağına çevir. [Eskizden CAD rehberi](skills/engineerr/references/sketch.md), JSON ile tanımlanan çokgen profili ve dairesel delikleri katı modele dönüştürüp STEP, STL ve 3MF çıktısını kontrol eden aracı içerir.
- [Dayanım analizi rehberi](skills/engineerr/references/strength.md) ve hesaplayıcı ile iki ideal dikdörtgen kiriş durumunda nominal eğilme gerilmesini ve sehim değerini hesapla. Karmaşık parçalar için uygun bir sonlu elemanlar çözücüsü kuruluysa analiz hazırlanabilir ve çalıştırılabilir. Birlikte gelen hesaplayıcı genel amaçlı bir FEA çözücüsü veya dayanım sertifikası değildir.

## Tasarım rehberleri

[Endüstriyel tasarım](skills/engineerr/references/industrial.md) · [Tolerans ve üretim](skills/engineerr/references/manufacturing.md) · [3D model ve sahne](skills/engineerr/references/mesh.md) · [Çok renkli baskı](skills/engineerr/references/color.md) · [Araçlar ve komutlar](skills/engineerr/references/tools.md) · [Doğrulama ve teslim](skills/engineerr/references/verification.md)

## Kontroller ve sınırlar

Araçlar üçgen yönlerini, kenarları, köşe bağlantılarını ve hacmi denetler. CAD modellerinde parçaların verilen konumda birbirine girip girmediğini de kontrol eder. STEP çıktısı CadQuery ile, 3MF çıktısı lib3mf ile yeniden açılır. [Otomatik testleri](tests/test_engineerr.py) çalıştırmak için aşağıdaki komutu kullan.

```sh
python -m unittest discover -s tests -v
```

[Blender betiği](tests/render.py) görselleri gerçek GLB dosyalarından üretir. Sunum için ışıklar ve kenarlarda ince yansımalar ekler. Örnekler fiziksel olarak basılmadı ve dilimlenmedi. Bu kontroller dayanımı, her yüzeyin kendiyle kesişmediğini veya yazıcındaki geçme kalitesini garanti etmez.

## Lisans

Engineerr ve projedeki özgün örnek modeller [MIT lisansıyla](LICENSE) yayımlanır. Yeniden dağıtırken lisans bildirimini koru. Dışarıdan eklenen modellerin, logoların ve diğer kaynakların kullanım koşullarını ayrıca kontrol et. MIT lisansı belirli bir ürün üzerindeki üçüncü taraf haklarını ortadan kaldırmaz.

Geliştiren [Demir Sürmeli](https://github.com/demirsrmli).
