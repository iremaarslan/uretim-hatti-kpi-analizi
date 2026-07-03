"""
Makine Ogrenmesi: Dusuk Verimli Vardiya Tahmini
-----------------------------------------------
Bir vardiyanin DUSUK verimli (verimlilik < %90) olup olmayacagini, o vardiya
BASLAMADAN once bilinebilecek ozelliklerden tahmin eden bir siniflandirma modeli.

Neden faydali? Planlama ekibi, riskli vardiyalari onceden gorup (or. yuksek
planli durus + gece vardiyasi) onlem alabilir.

Model: RandomForestClassifier
Ozellikler (girdi): hat, vardiya, planlanan_uretim, durus_dakika
Hedef (cikti)     : dusuk_verimlilik (1/0)

DIKKAT: 'gercek_uretim' ve 'verimlilik' MODELE VERILMEZ; cunku bunlar hedefin
kendisinden turer (veri sizintisi / data leakage olur).

Calistirma:
    python src/ml_model.py
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix

VERI_YOLU = "veri/uretim_verileri.csv"
CIKTI_KLASORU = "cikti"
ESIK = 0.90  # verimlilik esigi


def veri_hazirla():
    df = pd.read_csv(VERI_YOLU)
    df["verimlilik"] = df["gercek_uretim"] / df["planlanan_uretim"]
    df["dusuk_verimlilik"] = (df["verimlilik"] < ESIK).astype(int)

    # Ozellikler: sadece vardiya BASLAMADAN bilinebilecekler
    X = df[["hat", "vardiya", "planlanan_uretim", "durus_dakika"]].copy()
    X = pd.get_dummies(X, columns=["hat", "vardiya"], drop_first=True)
    y = df["dusuk_verimlilik"]
    return X, y


def main():
    X, y = veri_hazirla()
    print(f"Toplam ornek: {len(y)} | Dusuk verimli: {y.sum()} (%{y.mean()*100:.1f})\n")

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )

    model = RandomForestClassifier(n_estimators=200, random_state=42)
    model.fit(X_train, y_train)
    tahmin = model.predict(X_test)

    print("=" * 55)
    print("SINIFLANDIRMA RAPORU (test kumesi)")
    print("=" * 55)
    print(classification_report(y_test, tahmin, target_names=["Normal", "Dusuk verim"]))
    print("Karisiklik matrisi:\n", confusion_matrix(y_test, tahmin))
    print()

    # Ozellik onemi
    onem = pd.Series(model.feature_importances_, index=X.columns).sort_values()
    print("=" * 55)
    print("OZELLIK ONEMLERI (neyin verimliligi etkiledigi)")
    print("=" * 55)
    print(onem.sort_values(ascending=False).round(3))

    os.makedirs(CIKTI_KLASORU, exist_ok=True)
    plt.figure(figsize=(8, 4))
    onem.plot(kind="barh", color="#2b6cb0")
    plt.title("Ozellik Onemleri - Dusuk Verimlilik Tahmini")
    plt.xlabel("Onem")
    plt.tight_layout()
    plt.savefig(f"{CIKTI_KLASORU}/04_ml_ozellik_onemi.png", dpi=120)
    plt.close()
    print(f"\nGrafik '{CIKTI_KLASORU}/04_ml_ozellik_onemi.png' olarak kaydedildi.")


if __name__ == "__main__":
    main()
