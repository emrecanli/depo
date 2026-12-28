import pandas as pd
import matplotlib.pyplot as plt


def literatur_verisi_getir():
    """Sistematik literatür taraması sonucunda seçilen akademik çalışmaları döndürür."""
    veriler = {
        "Yazar": [
            "Tufan (2016)",
            "Kim ve Merriam (2004)",
            "Güngör ve Erdem (2018)",
            "Boulton-Lewis (2010)",
            "Yıldız ve Uysal (2015)"
        ],
        "Yil": [2016, 2004, 2018, 2010, 2015],
        "Motivasyon": [
            "Bilişsel sağlık ve sosyalleşme",
            "Bilişsel ilgi ve sosyal temas",
            "Yarım kalan eğitim hayali",
            "Teknolojiye ve değişime uyum",
            "İçsel tatmin ve esnek eğitim"
        ],
        "Kaynak": [
            "Gerontoloji İncelemesi",
            "EPS Ölçeği Anketi",
            "DergiPark",
            "Sistematik Derleme",
            "YÖK / İkincil Veri"
        ]
    }
    return pd.DataFrame(veriler)


def motivasyon_frekans_hesapla(df):
    """Motivasyon kategorilerinin frekans dağılımını sözlük olarak döndürür."""
    return df["Motivasyon"].value_counts().to_dict()


def grafik_olustur(df, dosya_adi="motivasyon_dagilimi.png"):
    """Motivasyon kategorilerini gösteren yatay çubuk grafik kaydeder."""
    sayimlar = df["Motivasyon"].value_counts()
    plt.figure(figsize=(8, 4.5))
    sayimlar.plot(kind="barh", color="#1e3a5f")
    plt.title("Emeklilik Döneminde Üniversite Okuma Motivasyonları")
    plt.xlabel("Çalışma Sayısı")
    plt.ylabel("Motivasyon Kategorisi")
    plt.tight_layout()
    plt.savefig(dosya_adi, dpi=150)
    plt.close()


if __name__ == "__main__":
    df = literatur_verisi_getir()
    print("=== Literatür Özet Tablosu ===")
    print(df.to_string(index=False))
    print("\nToplam İncelenen Kayıt Sayısı:", len(df))
    print("Motivasyon Frekansları:", motivasyon_frekans_hesapla(df))
    grafik_olustur(df)
    print("\nGrafik 'motivasyon_dagilimi.png' olarak kaydedildi.")