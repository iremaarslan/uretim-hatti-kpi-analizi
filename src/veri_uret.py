"""
Sentetik uretim verisi ureticisi.
--------------------------------
Atlas Denim staj deneyimine benzer sekilde, bir tekstil uretim hattina ait
gunluk uretim kayitlarini uretir. Veri tamamen sentetiktir (gercek firma
verisi degildir) ve sabit tohum (seed) ile her calistirmada ayni sonucu verir.

Calistirma:
    python src/veri_uret.py
"""

import numpy as np
import pandas as pd

# Sabit tohum -> tekrar uretilebilir (reproducible) veri
rng = np.random.default_rng(42)

# --- Parametreler ---
HATLAR = ["Hat-A", "Hat-B", "Hat-C"]
VARDIYALAR = ["Sabah", "Aksam", "Gece"]
BASLANGIC = "2025-01-01"
GUN_SAYISI = 90  # 3 aylik veri

kayitlar = []
tarihler = pd.date_range(BASLANGIC, periods=GUN_SAYISI, freq="D")

for tarih in tarihler:
    for hat in HATLAR:
        for vardiya in VARDIYALAR:
            # Her hattin kendine ozgu ortalama kapasitesi
            taban_kapasite = {"Hat-A": 1200, "Hat-B": 950, "Hat-C": 1400}[hat]
            # Gece vardiyasi biraz daha dusuk verimli
            vardiya_katsayi = {"Sabah": 1.0, "Aksam": 0.97, "Gece": 0.90}[vardiya]

            planlanan = int(taban_kapasite * vardiya_katsayi)

            # Durus suresi (dk): ara sira yuksek arizalar
            if rng.random() < 0.08:  # %8 ihtimalle buyuk arize
                durus = int(rng.uniform(90, 240))
            else:
                durus = int(rng.uniform(0, 45))

            # Gercek uretim orani (verimlilik):
            # Gercekci baglantilar -> makine ogrenmesi bu iliskileri ogrenebilsin:
            #   - taban ~%96
            #   - Gece/Aksam vardiyasi verimliligi biraz dusurur
            #   - yuksek durus suresi verimliligi belirgin dusurur
            oran = rng.normal(0.96, 0.03)
            oran -= {"Sabah": 0.0, "Aksam": 0.02, "Gece": 0.05}[vardiya]
            oran -= durus / 900.0  # 200 dk durus ~ -0.22 verimlilik
            oran = float(np.clip(oran, 0.70, 1.03))
            gercek = int(planlanan * oran)

            # Hatali urun: gece vardiyasinda ve yuksek durusta fire artar
            fire_taban = 0.03 + {"Sabah": 0.0, "Aksam": 0.005, "Gece": 0.012}[vardiya]
            fire_orani = float(np.clip(rng.normal(fire_taban, 0.012) + durus / 6000.0, 0.005, 0.10))
            hatali = int(gercek * fire_orani)

            kayitlar.append(
                {
                    "tarih": tarih.strftime("%Y-%m-%d"),
                    "hat": hat,
                    "vardiya": vardiya,
                    "planlanan_uretim": planlanan,
                    "gercek_uretim": gercek,
                    "hatali_urun": hatali,
                    "durus_dakika": durus,
                }
            )

df = pd.DataFrame(kayitlar)
cikti_yolu = "veri/uretim_verileri.csv"
df.to_csv(cikti_yolu, index=False, encoding="utf-8-sig")
print(f"{len(df)} satir veri uretildi -> {cikti_yolu}")
print(df.head())
