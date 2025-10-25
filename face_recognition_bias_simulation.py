"""
Yüz Tanıma Önyargısı Simülasyonu - Akademik Araştırma
====================================================

Bu simülasyon, kolluk kuvvetleri tarafından kullanılan yüz tanıma sistemlerinde
demografik önyargının nasıl ortaya çıkabileceğini gösterir. Gerçek kişisel bilgi
kullanmadan önyargının istatistiksel kalıplarını göstermek için sentetik veri kullanır.

Yazar: AI Araştırma Asistanı
Amaç: Algoritmik önyargının eğitimsel analizi
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Dict, List, Tuple
import warnings
warnings.filterwarnings('ignore')

class YuzTanimaOnyargiSimulatoru:
    """
    Demografik faktörlerin doğruluk ve adalet üzerindeki etkisini göstermek için
    önyargılı bir yüz tanıma sistemini simüle eder.
    """
    
    def __init__(self, dataset_size: int = 10000):
        self.dataset_size = dataset_size
        self.demographics = self._create_synthetic_demographics()
        self.bias_parameters = self._define_bias_parameters()
        
    def _create_synthetic_demographics(self) -> pd.DataFrame:
        """Sentetik demografik dağılım oluştur"""
        np.random.seed(42)  # For reproducible results
        
        # Demografik kategorileri tanımla
        ten_renkleri = ['Açık', 'Orta', 'Koyu']
        cinsiyetler = ['Erkek', 'Kadın']
        yas_gruplari = ['18-30', '31-50', '51-70']
        etnik_gruplar = ['Grup_A', 'Grup_B', 'Grup_C', 'Grup_D']
        
        # Sentetik veri seti oluştur
        data = []
        for i in range(self.dataset_size):
            person = {
                'id': f'kisi_{i:04d}',
                'ten_rengi': np.random.choice(ten_renkleri, p=[0.4, 0.4, 0.2]),
                'cinsiyet': np.random.choice(cinsiyetler, p=[0.5, 0.5]),
                'yas_grubu': np.random.choice(yas_gruplari, p=[0.3, 0.4, 0.3]),
                'etnik_grup': np.random.choice(etnik_gruplar, p=[0.3, 0.25, 0.25, 0.2]),
                'suclu_mu': np.random.choice([True, False], p=[0.1, 0.9])  # %10 suçlu
            }
            data.append(person)
            
        return pd.DataFrame(data)
    
    def _define_bias_parameters(self) -> Dict:
        """
        Gerçek dünya yüz tanıma önyargısını simüle eden önyargı parametrelerini tanımla.
        Bunlar algoritmik önyargı hakkında belgelenmiş araştırma bulgularına dayanır.
        """
        return {
            # Yanlış Pozitif Oranları (masumları suçlu veritabanına yanlış eşleştirme)
            'false_positive_rates': {
                'ten_rengi': {'Açık': 0.02, 'Orta': 0.05, 'Koyu': 0.12},
                'cinsiyet': {'Erkek': 0.08, 'Kadın': 0.03},
                'yas_grubu': {'18-30': 0.09, '31-50': 0.04, '51-70': 0.06},
                'etnik_grup': {'Grup_A': 0.02, 'Grup_B': 0.08, 'Grup_C': 0.11, 'Grup_D': 0.15}
            },
            # Yanlış Negatif Oranları (gerçek suçluları tanıyamama)
            'false_negative_rates': {
                'ten_rengi': {'Açık': 0.15, 'Orta': 0.20, 'Koyu': 0.35},
                'cinsiyet': {'Erkek': 0.18, 'Kadın': 0.25},
                'yas_grubu': {'18-30': 0.12, '31-50': 0.20, '51-70': 0.28},
                'etnik_grup': {'Grup_A': 0.15, 'Grup_B': 0.22, 'Grup_C': 0.28, 'Grup_D': 0.35}
            }
        }
    
    def simulate_recognition_results(self) -> pd.DataFrame:
        """Önyargı ile yüz tanıma sonuçlarını simüle et"""
        results = []
        
        for _, person in self.demographics.iterrows():
            # Önyargı ayarlı hata oranlarını hesapla
            fp_rate = self._calculate_combined_bias_rate(person, 'false_positive')
            fn_rate = self._calculate_combined_bias_rate(person, 'false_negative')
            
            # Tanıma sonucunu simüle et
            if person['suclu_mu']:
                # Suçlular için: sistem onları tanıyamazsa yanlış negatif
                correctly_identified = np.random.random() > fn_rate
                result = 'dogru_eslesme' if correctly_identified else 'yanlis_negatif'
            else:
                # Suçlu olmayanlar için: sistem onları yanlış eşleştirirse yanlış pozitif
                incorrectly_identified = np.random.random() < fp_rate
                result = 'yanlis_pozitif' if incorrectly_identified else 'dogru_eslesme_degil'
            
            results.append({
                'kisi_id': person['id'],
                'ten_rengi': person['ten_rengi'],
                'cinsiyet': person['cinsiyet'],
                'yas_grubu': person['yas_grubu'],
                'etnik_grup': person['etnik_grup'],
                'suclu_mu': person['suclu_mu'],
                'tanima_sonucu': result,
                'fp_orani': fp_rate,
                'fn_orani': fn_rate
            })
        
        return pd.DataFrame(results)
    
    def _calculate_combined_bias_rate(self, person: pd.Series, rate_type: str) -> float:
        """Birden fazla demografik faktörden birleşik önyargı oranını hesapla"""
        rates = self.bias_parameters[rate_type + '_rates']
        
        # Her demografik faktör için oranları al
        ten_rate = rates['ten_rengi'][person['ten_rengi']]
        cinsiyet_rate = rates['cinsiyet'][person['cinsiyet']]
        yas_rate = rates['yas_grubu'][person['yas_grubu']]
        etnik_rate = rates['etnik_grup'][person['etnik_grup']]
        
        # Oranları birleştir (birikimli önyargı etkisini göstermek için maksimum kullan)
        combined_rate = max(ten_rate, cinsiyet_rate, yas_rate, etnik_rate)
        
        # Simülasyonu daha gerçekçi yapmak için biraz rastgelelik ekle
        noise = np.random.normal(0, 0.01)
        return max(0, min(1, combined_rate + noise))
    
    def analyze_bias_metrics(self, results: pd.DataFrame) -> Dict:
        """Demografik gruba göre önyargı metriklerini hesapla"""
        metrics = {}
        
        for category in ['ten_rengi', 'cinsiyet', 'yas_grubu', 'etnik_grup']:
            category_metrics = {}
            
            for group in results[category].unique():
                group_data = results[results[category] == group]
                
                # Metrikleri hesapla
                total_criminals = group_data[group_data['suclu_mu'] == True]
                total_innocent = group_data[group_data['suclu_mu'] == False]
                
                if len(total_criminals) > 0:
                    false_negatives = len(total_criminals[total_criminals['tanima_sonucu'] == 'yanlis_negatif'])
                    fn_rate = false_negatives / len(total_criminals)
                else:
                    fn_rate = 0
                
                if len(total_innocent) > 0:
                    false_positives = len(total_innocent[total_innocent['tanima_sonucu'] == 'yanlis_pozitif'])
                    fp_rate = false_positives / len(total_innocent)
                else:
                    fp_rate = 0
                
                # Genel doğruluk
                correct_matches = len(group_data[group_data['tanima_sonucu'] == 'dogru_eslesme'])
                correct_non_matches = len(group_data[group_data['tanima_sonucu'] == 'dogru_eslesme_degil'])
                accuracy = (correct_matches + correct_non_matches) / len(group_data)
                
                category_metrics[group] = {
                    'yanlis_pozitif_orani': fp_rate,
                    'yanlis_negatif_orani': fn_rate,
                    'dogruluk': accuracy,
                    'ornek_boyutu': len(group_data)
                }
            
            metrics[category] = category_metrics
        
        return metrics
    
    def create_bias_visualizations(self, results: pd.DataFrame, metrics: Dict):
        """Önyargı kalıplarını gösteren görselleştirmeler oluştur"""
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle('Yüz Tanıma Önyargısı Analizi', fontsize=16, fontweight='bold')
        
        # 1. Demografik Gruplara Göre Yanlış Pozitif Oranları
        ax1 = axes[0, 0]
        fp_data = []
        for category, groups in metrics.items():
            for group, data in groups.items():
                fp_data.append({
                    'Kategori': category,
                    'Grup': group,
                    'Yanlış Pozitif Oranı': data['yanlis_pozitif_orani']
                })
        
        fp_df = pd.DataFrame(fp_data)
        sns.barplot(data=fp_df, x='Kategori', y='Yanlış Pozitif Oranı', hue='Grup', ax=ax1)
        ax1.set_title('Demografik Gruba Göre Yanlış Pozitif Oranları')
        ax1.set_ylabel('Yanlış Pozitif Oranı')
        ax1.tick_params(axis='x', rotation=45)
        
        # 2. Demografik Gruplara Göre Yanlış Negatif Oranları
        ax2 = axes[0, 1]
        fn_data = []
        for category, groups in metrics.items():
            for group, data in groups.items():
                fn_data.append({
                    'Kategori': category,
                    'Grup': group,
                    'Yanlış Negatif Oranı': data['yanlis_negatif_orani']
                })
        
        fn_df = pd.DataFrame(fn_data)
        sns.barplot(data=fn_df, x='Kategori', y='Yanlış Negatif Oranı', hue='Grup', ax=ax2)
        ax2.set_title('Demografik Gruba Göre Yanlış Negatif Oranları')
        ax2.set_ylabel('Yanlış Negatif Oranı')
        ax2.tick_params(axis='x', rotation=45)
        
        # 3. Demografik Gruplara Göre Doğruluk
        ax3 = axes[1, 0]
        acc_data = []
        for category, groups in metrics.items():
            for group, data in groups.items():
                acc_data.append({
                    'Kategori': category,
                    'Grup': group,
                    'Doğruluk': data['dogruluk']
                })
        
        acc_df = pd.DataFrame(acc_data)
        sns.barplot(data=acc_df, x='Kategori', y='Doğruluk', hue='Grup', ax=ax3)
        ax3.set_title('Demografik Gruba Göre Doğruluk')
        ax3.set_ylabel('Doğruluk')
        ax3.tick_params(axis='x', rotation=45)
        
        # 4. Önyargı Etkisi Karşılaştırması
        ax4 = axes[1, 1]
        # Basitleştirilmiş önyargı karşılaştırması oluştur
        bias_comparison = []
        for category, groups in metrics.items():
            for group, data in groups.items():
                bias_score = data['yanlis_pozitif_orani'] + data['yanlis_negatif_orani']
                bias_comparison.append({
                    'Kategori': category,
                    'Grup': group,
                    'Önyargı Skoru': bias_score
                })
        
        bias_df = pd.DataFrame(bias_comparison)
        sns.barplot(data=bias_df, x='Kategori', y='Önyargı Skoru', hue='Grup', ax=ax4)
        ax4.set_title('Demografik Gruba Göre Önyargı Etkisi\n(Yüksek değerler = Daha fazla önyargı)')
        ax4.set_ylabel('Birleşik Önyargı Skoru (YP + YN)')
        ax4.tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        plt.savefig('yuz_tanima_onyargi_analizi.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    def generate_ethical_analysis(self, metrics: Dict) -> str:
        """Önyargı etkisi ve azaltma konusunda etik yansıma oluştur"""
        analysis = """
ETİK ANALİZ: Kolluk Kuvvetlerinde Yüz Tanıma Önyargısı
======================================================

GERÇEK DÜNYA POLİSLİK ETKİSİ:
-----------------------------
1. YANLIŞ POZİTİFLER (Masum insanların yanlış suçlu olarak tanımlanması):
   - Haksız tutuklamalara ve tacizlere yol açar
   - Kolluk kuvvetlerine güvensizlik yaratır
   - Marjinal toplulukları orantısız etkiler
   - Yanlış suç kayıtlarına neden olabilir

2. YANLIŞ NEGATİFLER (Suçluların tanınmaması):
   - Gerçek suçluların tespitten kaçmasına izin verir
   - Kamu güvenliğini tehlikeye atar
   - Gözetim sistemlerinin etkinliğini azaltır

GÖZLEMLENEN DEMOGRAFİK EŞİTSİZLİKLER:
-----------------------------------
"""
        
        # Simülasyondan özel bulguları ekle
        for category, groups in metrics.items():
            analysis += f"\n{category.upper()}:\n"
            for group, data in groups.items():
                analysis += f"  - {group}: YP={data['yanlis_pozitif_orani']:.3f}, YN={data['yanlis_negatif_orani']:.3f}, D={data['dogruluk']:.3f}\n"
        
        analysis += """
AZALTMA STRATEJİLERİ:
--------------------
1. VERİ SETİ ÇEŞİTLİLİĞİ:
   - Eğitim verilerinin tüm demografik grupları eşit temsil etmesini sağla
   - Çeşitli aydınlatma koşulları, açılar ve ifadeler dahil et
   - Veri seti kompozisyonunun düzenli denetimi

2. ALGORİTMİK ADALET:
   - Dağıtımdan önce önyargı testleri uygula
   - Adalet metrikleri kullan (eşitlenmiş odds, demografik eşitlik)
   - Güncellenmiş veri setleri ile düzenli model yeniden eğitimi

3. İNSAN DENETİMİ:
   - Tüm eşleşmeler için insan doğrulaması gerektir
   - Demografik gruba göre değişen güven eşikleri uygula
   - Düzenli önyargı denetimleri ve performans izleme

4. ŞEFFAFLIK VE SORUMLULUK:
   - Demografik gruba göre sistem performansının kamu raporlaması
   - Bağımsız üçüncü taraf önyargı testleri
   - Sistemlerin ne zaman kullanılabileceğine dair net yönergeler

5. YASAL VE POLİTİKA ÇERÇEVELERİ:
   - Yüz tanıma kullanımında katı düzenlemeler
   - Belirli bağlamlarda kullanım yasağı
   - Algoritmik kararlara itiraz hakkı

SONUÇ:
------
Bu simülasyon, yüz tanıma sistemlerindeki algoritmik önyargının ciddi gerçek dünya
sonuçları olabileceğini göstermektedir. Demografik gruplar arasındaki orantısız hata
oranları, teknolojinin mevcut toplumsal önyargıları nasıl sürdürebileceğini ve
artırabileceğini göstermektedir. Bu sorunları ele almak, teknik, yasal ve sosyal
çözümleri içeren çok yönlü bir yaklaşım gerektirir.

Hedef, sadece doğru değil, aynı zamanda tüm demografik gruplar arasında adil ve
eşitlikçi yüz tanıma sistemleri geliştirmek olmalıdır.
"""
        
        return analysis

def main():
    """Tam önyargı simülasyonu ve analizini çalıştır"""
    print("Akademik Araştırma için Yüz Tanıma Önyargısı Simülasyonu")
    print("=" * 60)
    print("Bu simülasyon yüz tanıma sistemlerindeki algoritmik önyargı kalıplarını gösterir.")
    print("Tüm veriler sentetiktir ve sadece eğitim amaçlı kullanılır.\n")
    
    # Simülatörü başlat
    simulator = YuzTanimaOnyargiSimulatoru(dataset_size=10000)
    
    print("1. Sentetik veri seti oluşturuluyor...")
    print(f"   Veri seti boyutu: {simulator.dataset_size:,} sentetik yüz")
    print(f"   Demografik: {simulator.demographics['ten_rengi'].value_counts().to_dict()}")
    
    print("\n2. Önyargılı tanıma sonuçları simüle ediliyor...")
    results = simulator.simulate_recognition_results()
    
    print("\n3. Önyargı metrikleri analiz ediliyor...")
    metrics = simulator.analyze_bias_metrics(results)
    
    # Özet istatistikleri yazdır
    print("\n4. ÖNYARGI ANALİZİ ÖZETİ:")
    print("-" * 40)
    
    for category, groups in metrics.items():
        print(f"\n{category.upper()}:")
        for group, data in groups.items():
            print(f"  {group:>10}: YP={data['yanlis_pozitif_orani']:.3f}, "
                  f"YN={data['yanlis_negatif_orani']:.3f}, "
                  f"D={data['dogruluk']:.3f} (n={data['ornek_boyutu']})")
    
    print("\n5. Görselleştirmeler oluşturuluyor...")
    simulator.create_bias_visualizations(results, metrics)
    
    print("\n6. Etik analiz oluşturuluyor...")
    ethical_analysis = simulator.generate_ethical_analysis(metrics)
    
    # Analizi dosyaya kaydet
    with open('etik_analiz.txt', 'w', encoding='utf-8') as f:
        f.write(ethical_analysis)
    
    print("\n" + "="*60)
    print("SİMÜLASYON TAMAMLANDI")
    print("="*60)
    print("Oluşturulan dosyalar:")
    print("- yuz_tanima_onyargi_analizi.png (görselleştirmeler)")
    print("- etik_analiz.txt (detaylı etik analiz)")
    print("\nBu simülasyon, kolluk kuvvetleri teknolojilerinde")
    print("algoritmik önyargıyı ele almanın önemini göstermektedir.")

if __name__ == "__main__":
    main()
