"""
Uretim Hatti KPI Analizi
------------------------
Gunluk uretim verilerini okur, temel endustri muhendisligi KPI'larini
hesaplar ve ozet grafikleri 'cikti/' klasorune kaydeder.

Hesaplanan KPI'lar:
    - Verimlilik (%)      = gercek_uretim / planlanan_uretim
    - Fire orani (%)      = hatali_urun / gercek_uretim
    - Toplam durus (dk)   = durus surelerinin toplami
    - Saglam uretim adedi = gercek_uretim - hatali_urun

Calistirma:
    python src/analiz.py
"""

import os
import pandas as pd
import matplotlib.pyplot as plt

VERI_YOLU = "veri/uretim_verileri.csv"
CIKTI_KLASORU = "cikti"


def veri_yukle(yol: str) -> pd.DataFrame:
    """CSV'yi okur ve tarih sutununu tarih tipine cevirir."""
    df = pd.read_csv(yol)
    df["tarih"] = pd.to_datetime(df["tarih"])
    return df


def kpi_hesapla(df: pd.DataFrame) -> pd.DataFrame:
    """Satir bazinda tureti (KPI) sutunlari ekler."""
    df = df.copy()
    df["verimlilik"] = df["gercek_uretim"] / df["planlanan_uretim"]
    df["fire_orani"] = df["hatali_urun"] / df["gercek_uretim"]
    df["saglam_uretim"] = df["gercek_uretim"] - df["hatali_urun"]
    return df


def ozet_yazdir(df: pd.DataFrame) -> None:
    """Genel ve hat bazinda ozet tabloyu ekrana basar."""
    print("=" * 55)
    print("GENEL OZET")
    print("=" * 55)
    print(f"Toplam gercek uretim   : {df['gercek_uretim'].sum():,} adet")
    print(f"Toplam saglam uretim   : {df['saglam_uretim'].sum():,} adet")
    print(f"Ortalama verimlilik    : {df['verimlilik'].mean() * 100:.1f} %")
    print(f"Ortalama fire orani    : {df['fire_orani'].mean() * 100:.2f} %")
    print(f"Toplam durus suresi    : {df['durus_dakika'].sum():,} dk")
    print()

    print("=" * 55)
    print("HAT BAZINDA OZET")
    print("=" * 55)
    hat_ozet = df.groupby("hat").agg(
        gercek_uretim=("gercek_uretim", "sum"),
        ort_verimlilik=("verimlilik", "mean"),
        ort_fire=("fire_orani", "mean"),
        toplam_durus=("durus_dakika", "sum"),
    )
    hat_ozet["ort_verimlilik"] = (hat_ozet["ort_verimlilik"] * 100).round(1)
    hat_ozet["ort_fire"] = (hat_ozet["ort_fire"] * 100).round(2)
    print(hat_ozet)
    print()
    return hat_ozet


def grafik_ciz(df: pd.DataFrame, hat_ozet: pd.DataFrame) -> None:
    """Ozet grafikleri olusturur ve PNG olarak kaydeder."""
    os.makedirs(CIKTI_KLASORU, exist_ok=True)

    # 1) Gunluk toplam uretim trendi
    gunluk = df.groupby("tarih")["gercek_uretim"].sum()
    plt.figure(figsize=(11, 4))
    plt.plot(gunluk.index, gunluk.values, color="#2b6cb0")
    plt.title("Gunluk Toplam Uretim Trendi")
    plt.xlabel("Tarih")
    plt.ylabel("Uretim (adet)")
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(f"{CIKTI_KLASORU}/01_gunluk_uretim_trendi.png", dpi=120)
    plt.close()

    # 2) Hat bazinda ortalama verimlilik
    plt.figure(figsize=(7, 4))
    plt.bar(hat_ozet.index, hat_ozet["ort_verimlilik"], color="#38a169")
    plt.title("Hat Bazinda Ortalama Verimlilik (%)")
    plt.ylabel("Verimlilik (%)")
    plt.ylim(0, 100)
    for i, v in enumerate(hat_ozet["ort_verimlilik"]):
        plt.text(i, v + 1, f"{v}%", ha="center")
    plt.tight_layout()
    plt.savefig(f"{CIKTI_KLASORU}/02_hat_verimlilik.png", dpi=120)
    plt.close()

    # 3) Vardiya bazinda ortalama fire orani
    vardiya_fire = df.groupby("vardiya")["fire_orani"].mean() * 100
    vardiya_fire = vardiya_fire.reindex(["Sabah", "Aksam", "Gece"])
    plt.figure(figsize=(7, 4))
    plt.bar(vardiya_fire.index, vardiya_fire.values, color="#dd6b20")
    plt.title("Vardiya Bazinda Ortalama Fire Orani (%)")
    plt.ylabel("Fire orani (%)")
    plt.tight_layout()
    plt.savefig(f"{CIKTI_KLASORU}/03_vardiya_fire.png", dpi=120)
    plt.close()

    print(f"Grafikler '{CIKTI_KLASORU}/' klasorune kaydedildi.")


def main() -> None:
    df = veri_yukle(VERI_YOLU)
    df = kpi_hesapla(df)
    hat_ozet = ozet_yazdir(df)
    grafik_ciz(df, hat_ozet)

    # Islenmis veriyi de disari yaz (PowerBI/Excel ile kullanilabilir)
    os.makedirs(CIKTI_KLASORU, exist_ok=True)
    df.to_csv(f"{CIKTI_KLASORU}/islenmis_veri.csv", index=False, encoding="utf-8-sig")
    print(f"Islenmis veri '{CIKTI_KLASORU}/islenmis_veri.csv' olarak kaydedildi.")


if __name__ == "__main__":
    main()
