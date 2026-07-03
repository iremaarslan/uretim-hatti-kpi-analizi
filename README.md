# 📊 Üretim Hattı Günlük Çıktı & KPI Analizi

> **Alan:** Veri Analizi · Üretim Planlama · Endüstri Mühendisliği
> **Araçlar:** Python · pandas · matplotlib

Bir tekstil üretim tesisinin günlük üretim kayıtlarını analiz eden temel bir veri
analizi projesidir. Ham üretim verilerinden anlamlı **KPI'lar** (Temel Performans
Göstergeleri) üretmeyi ve sonuçları görselleştirmeyi amaçlar.

> 💡 Bu proje, Atlas Denim'deki **üretim planlama** staj deneyimindeki "sahadan gelen
> operasyonel verilerin toplanması, doğrulanması ve standart formata işlenmesi"
> sürecinin küçük bir uygulamasıdır.

---

## 🎯 Neyi Gösteriyor?

- Ham CSV verisini pandas ile okuma ve temizleme
- Türetilmiş metrik (KPI) sütunları oluşturma
- `groupby` ile hat / vardiya bazında özet çıkarma
- matplotlib ile trend ve karşılaştırma grafikleri
- İşlenmiş veriyi PowerBI/Excel için dışa aktarma

## 📈 Hesaplanan KPI'lar

| KPI | Formül |
|-----|--------|
| Verimlilik (%) | gerçek üretim / planlanan üretim |
| Fire oranı (%) | hatalı ürün / gerçek üretim |
| Sağlam üretim | gerçek üretim − hatalı ürün |
| Toplam duruş (dk) | duruş sürelerinin toplamı |

## 🗂️ Klasör Yapısı

```
01-uretim-hatti-kpi-analizi/
├── veri/
│   └── uretim_verileri.csv      # Sentetik ham veri (90 gün, 3 hat, 3 vardiya)
├── src/
│   ├── veri_uret.py             # Sentetik veriyi üretir
│   ├── analiz.py                # KPI hesaplar + grafik üretir
│   └── ml_model.py              # 🤖 Düşük verimlilik tahmini (RandomForest)
├── analiz_defteri.ipynb         # 📓 İnteraktif Jupyter defteri (çıktılar gömülü)
├── cikti/                       # Grafikler ve işlenmiş veri (script üretir)
├── requirements.txt
└── README.md
```

## 🚀 Nasıl Çalıştırılır?

```bash
# 1) Gerekli kütüphaneleri kur
pip install -r requirements.txt

# 2) (İsteğe bağlı) Veriyi yeniden üret
python src/veri_uret.py

# 3) Analizi çalıştır
python src/analiz.py

# 4) Makine öğrenmesi modelini çalıştır
python src/ml_model.py

# 5) İnteraktif defteri aç (isteğe bağlı)
jupyter notebook analiz_defteri.ipynb
```

Çalıştırdıktan sonra `cikti/` klasöründe grafikler ve `islenmis_veri.csv` oluşur.

## 🤖 Makine Öğrenmesi Bölümü

`src/ml_model.py`, bir vardiya **başlamadan önce** bilinen bilgilerden (hat, vardiya,
planlanan üretim, planlı duruş) o vardiyanın **düşük verimli** olup olmayacağını tahmin
eden bir **RandomForest** sınıflandırıcısı kurar.

- **Doğruluk:** ~%74 (test kümesi)
- **En etkili faktörler:** duruş süresi (%74 önem) ve gece vardiyası (%14) — modelin
  öğrendiği ilişki, sahadaki mühendislik sezgisiyle örtüşüyor.
- **Not:** `gercek_uretim` ve `verimlilik` bilinçli olarak modele verilmez (veri sızıntısını
  önlemek için).

## 📊 Örnek Çıktılar

| Grafik | Açıklama |
|--------|----------|
| `01_gunluk_uretim_trendi.png` | Günlük toplam üretimin zaman içindeki değişimi |
| `02_hat_verimlilik.png` | Hat bazında ortalama verimlilik karşılaştırması |
| `03_vardiya_fire.png` | Vardiya bazında ortalama fire oranı |

## 🔎 Örnek Bulgular (sentetik veri üzerinden)

- Ortalama verimlilik **~%94**, ortalama fire oranı **~%2,8**
- Gece vardiyasında verimlilik diğer vardiyalara göre daha düşük
- Hatlar arasında verimlilik farkı, kapasite planlaması için sinyal veriyor

---

### 🔧 Geliştirme Fikirleri (sonraki adımlar)
- OEE (Genel Ekipman Etkinliği) metriğini ekle
- Duruş nedenlerini kategorize edip Pareto analizi yap
- Sonuçları PowerBI'a taşıyıp interaktif dashboard yap (bkz. Proje 2)
