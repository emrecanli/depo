# Emeklilik Döneminde Üniversite Okuma İsteğinin Nedenleri

**Öğrenci:** Süleyman Emre Canlı (361526043)  
**Üniversite:** Marmara Üniversitesi  
**Ders:** Araştırma Yöntem ve Teknikleri — Final Projesi  

## Proje Hakkında
Bu depo, emeklilik dönemindeki bireylerin yükseköğretime (lisans, ön lisans, ikinci üniversite ve üçüncü yaş üniversitesi programlarına) yönelme nedenlerini sistematik literatür araştırması ve açık ikincil veri kaynakları (DergiPark, YÖK Ulusal Tez Merkezi, TÜİK) çerçevesinde inceleyen çalışmanın Python analiz kodlarını ve PyTest doğrulama senaryolarını içerir.

## Dosya Yapısı
* `README.md` — Proje açıklaması, kullanılan kütüphaneler ve kurulum/çalıştırma rehberi.
* `analiz.py` — İncelenen akademik kaynakların veri çerçevesini oluşturan, motivasyon frekanslarını hesaplayan ve grafik üreten Python betiği.
* `test_analiz.py` — `analiz.py` modülünü 5 farklı test senaryosuyla doğrulayan PyTest dosyası.

## Kullanılan Kütüphaneler
* `pandas` — Veri çerçevesi (DataFrame) oluşturma ve analiz.
* `matplotlib` — Motivasyon dağılım grafiğinin oluşturulması.
* `pytest` — Birim test (unit testing) ve doğrulama senaryolarının çalıştırılması.

## Kurulum ve Çalıştırma
Gerekli kütüphaneleri yüklemek için:
```bash
pip install pandas matplotlib pytest
```

Veri analizini ve grafik üretimini çalıştırmak için:
```bash
python analiz.py
```

Birim testlerini (PyTest) çalıştırmak için:
```bash
pytest test_analiz.py -v
```