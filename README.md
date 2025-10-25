# Yüz Tanıma Önyargısı Simülasyonu 🚨

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Research](https://img.shields.io/badge/Type-Academic%20Research-orange.svg)](https://github.com)

## 📋 Proje Özeti

> **Amaç:** Kolluk kuvvetlerinde kullanılan yüz tanıma sistemlerinde demografik önyargıyı simüle etmek, göstermek ve etik açıdan değerlendirmek.

Bu simülasyon, kolluk kuvvetleri tarafından kullanılan yüz tanıma sistemlerinde demografik önyargının nasıl ortaya çıkabileceğini gösterir. Gerçek kişisel bilgi kullanmadan önyargının istatistiksel kalıplarını göstermek için sentetik veri kullanır.

> **🔒 ÖNEMLİ UYARI:** Bu proje sadece eğitim ve akademik araştırma amaçlıdır. Tüm veriler sentetiktir ve gerçek kişisel bilgi kullanılmaz.

## 🔬 Proje Açıklaması

### 🎯 Simülasyonun Amacı
Yüz tanıma sistemlerindeki algoritmik önyargıyı göstermek için tasarlanmıştır. Sistem, farklı demografik gruplar için farklı hata oranları simüle ederek, teknolojinin toplumsal önyargıları nasıl sürdürebileceğini ve artırabileceğini gösterir.

### 🛠️ Kullanılan Yöntemler

| Yöntem | Açıklama |
|--------|----------|
| **Sentetik Veri Seti** | 10,000 sentetik yüz profili |
| **Önyargı Parametreleri** | Araştırma bulgularına dayalı gerçekçi hata oranları |
| **Hata Oranları** | Demografik gruplara göre farklılaşan yanlış pozitif/negatif oranları |
| **Birleşik Model** | Birden fazla demografik faktörün etkileşimi |

### 👥 Demografik Faktörler

| Kategori | Değerler |
|----------|----------|
| **Ten Rengi** | Açık, Orta, Koyu |
| **Cinsiyet** | Erkek, Kadın |
| **Yaş Grubu** | 18-30, 31-50, 51-70 |
| **Etnik Grup** | Grup_A, Grup_B, Grup_C, Grup_D |

## ⚙️ Kurulum ve Gereksinimler

### 📋 Sistem Gereksinimleri
- **Python:** >=3.9
- **İşletim Sistemi:** Windows, macOS, Linux

### 📦 Gerekli Paketler
```bash
numpy>=1.21.0
pandas>=1.3.0
matplotlib>=3.4.0
seaborn>=0.11.0
```

### 🚀 Kurulum Adımları

#### 1. Sanal Ortam Oluşturma (Önerilen)
```bash
# venv kullanarak
python -m venv bias_simulation_env
source bias_simulation_env/bin/activate  # Linux/Mac
# veya
bias_simulation_env\Scripts\activate     # Windows

# conda kullanarak
conda create -n bias_simulation python=3.9
conda activate bias_simulation
```

#### 2. Paketleri Yükleme
```bash
# requirements.txt ile (önerilen)
pip install -r requirements.txt

# Manuel kurulum
pip install numpy pandas matplotlib seaborn
```

## 🚀 Kullanım

### Simülasyonu Çalıştırma
```bash
python face_recognition_bias_simulation.py
```

### 📊 Çıktı Dosyaları

| Dosya | Açıklama |
|-------|----------|
| [📈 Önyargı Analizi Görselleştirmesi](yuz_tanima_onyargi_analizi.png) | Demografik gruplara göre önyargı skorlarını gösteren grafikler |
| [📄 Etik Analiz Raporu](etik_analiz.txt) | Detaylı etik analiz ve azaltma stratejileri |

## 📊 Örnek Görseller ve Analiz

### 📈 Önyargı Analizi Görselleştirmesi

![Önyargı Analizi](yuz_tanima_onyargi_analizi.png)

*Yukarıdaki grafik, demografik gruplara göre önyargı skorlarını göstermektedir.*

### 📋 Etik Analiz Özeti

Simülasyon sonuçlarından en yüksek yanlış pozitif/negatif oranları:

| Demografik Grup | Yanlış Pozitif | Yanlış Negatif | Doğruluk |
|-----------------|----------------|----------------|----------|
| **Ten Rengi - Koyu** | 0.126 | 0.313 | 0.854 |
| **Etnik Grup - Grup_D** | 0.140 | 0.310 | 0.843 |
| **Etnik Grup - Grup_C** | 0.108 | 0.338 | 0.868 |
| **Yaş Grubu - 18-30** | 0.109 | 0.319 | 0.870 |

## ⚖️ Etik ve Araştırma Notları

### 🌍 Önyargının Toplumsal Etkisi

#### 🚨 Yanlış Pozitifler (Masum insanların yanlış suçlu olarak tanımlanması)
- Haksız tutuklamalara ve tacizlere yol açar
- Kolluk kuvvetlerine güvensizlik yaratır
- Marjinal toplulukları orantısız etkiler
- Yanlış suç kayıtlarına neden olabilir

#### ⚠️ Yanlış Negatifler (Suçluların tanınmaması)
- Gerçek suçluların tespitten kaçmasına izin verir
- Kamu güvenliğini tehlikeye atar
- Gözetim sistemlerinin etkinliğini azaltır

### 🛡️ Azaltma Stratejileri

1. **📊 Veri Seti Çeşitliliği**
   - Eğitim verilerinin tüm demografik grupları eşit temsil etmesini sağla
   - Çeşitli aydınlatma koşulları, açılar ve ifadeler dahil et

2. **⚖️ Algoritmik Adalet**
   - Dağıtımdan önce önyargı testleri uygula
   - Adalet metrikleri kullan (eşitlenmiş odds, demografik eşitlik)

3. **👥 İnsan Denetimi**
   - Tüm eşleşmeler için insan doğrulaması gerektir
   - Demografik gruba göre değişen güven eşikleri uygula

4. **🔍 Şeffaflık ve Sorumluluk**
   - Demografik gruba göre sistem performansının kamu raporlaması
   - Bağımsız üçüncü taraf önyargı testleri

5. **📜 Yasal ve Politika Çerçeveleri**
   - Yüz tanıma kullanımında katı düzenlemeler
   - Belirli bağlamlarda kullanım yasağı

> **📝 Not:** Tüm veriler sentetiktir ve sadece eğitim/araştırma amaçlıdır.

## 📄 Lisans ve Yazar

**Lisans:** MIT License © 2025 AI Araştırma Asistanı

---

## 🎯 Sonuç ve Yorumlar

Bu simülasyonu çalıştırdıktan sonra şunları bekleyebilirsiniz:

### 📈 Beklenen Çıktılar
- **Görselleştirmeler**: Demografik gruplar arasındaki önyargı farklılıklarını gösteren grafikler
- **İstatistiksel Analiz**: Her demografik grup için detaylı hata oranları
- **Etik Rapor**: Önyargının toplumsal etkisi ve azaltma stratejileri

### 🔬 Akademik Kullanım
Bu araç şunlar için uygundur:
- AI etiği üzerine Bilgisayar Bilimleri dersleri
- Algoritmik önyargı üzerine kolluk kuvvetleri eğitimi
- Algoritmik adalet araştırması
- AI düzenlemesi üzerine politika geliştirme

### 📚 Referanslar
Bu simülasyon, yüz tanıma sistemlerindeki algoritmik önyargı hakkında yapılan akademik araştırmalara dayanmaktadır. Detaylı referanslar için [etik_analiz.txt](etik_analiz.txt) dosyasına bakınız.

---

> **🔒 Bu proje sadece akademik ve eğitim amaçlıdır.**
