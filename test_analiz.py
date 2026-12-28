import pytest

# 'analiz' modülü bulunamadığı için import kaldırıldı; fonksiyonlar doğrudan notebook ortamından okunacaktır.


def test_ts01_veri_bos_degil():
    """TS-01: Literatür veri çerçevesi boş olmamalı ve en az 5 kayıt içermelidir."""
    df = literatur_verisi_getir()
    assert len(df) >= 5, "Literatür veri çerçevesi en az 5 kayıt içermelidir."


def test_ts02_zorunlu_sutunlar():
    """TS-02: Yazar, Motivasyon ve Kaynak sütunları veri setinde mevcut olmalıdır."""
    df = literatur_verisi_getir()
    beklenen = {"Yazar", "Motivasyon", "Kaynak"}
    assert beklenen.issubset(set(df.columns)), "Zorunlu sütunlar eksik."


def test_ts03_frekans_toplami():
    """TS-03: Motivasyon frekanslarının toplamı toplam kayıt sayısına eşit olmalıdır."""
    df = literatur_verisi_getir()
    frekanslar = motivasyon_frekans_hesapla(df)
    assert sum(frekanslar.values()) == len(df), "Frekans toplamı kayıt sayısına eşit olmalıdır."


def test_ts04_eksik_veri_yok():
    """TS-04: Kritik sütunlarda eksik (NaN) değer bulunmamalıdır."""
    df = literatur_verisi_getir()
    assert df.isna().sum().sum() == 0, "Veri setinde eksik (NaN) değer bulunmamalıdır."


def test_ts05_gecerli_kaynaklar():
    """TS-05: Tüm kaynak adları tanımlı akademik kaynak kümesinde yer almalıdır."""
    df = literatur_verisi_getir()
    gecerli_kaynaklar = {
        "Gerontoloji İncelemesi",
        "EPS Ölçeği Anketi",
        "DergiPark",
        "Sistematik Derleme",
        "YÖK / İkincil Veri"
    }
    assert set(df["Kaynak"]).issubset(gecerli_kaynaklar), "Tanımsız kaynak adı bulundu."