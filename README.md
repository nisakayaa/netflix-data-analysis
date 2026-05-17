# Netflix Data Analysis

Netflix kataloğundaki ~8800 başlığı (film + dizi) inceleyip platformun içerik stratejisini anlamaya çalıştığım proje. Bu proje aslında **en çok zorlandığım** projelerden biri oldu — kulağa basit gelse de "listed_in" (tür) ve "duration" gibi sütunlardaki kirli stringlerle uğraşmak sandığımdan zor çıktı.

## Sorduğum sorular

- Netflix daha çok film mi dizi mi ekliyor? Yıllar içinde değişti mi?
- Hangi ülkelerin içeriği daha çok? Türkiye ne durumda?
- En aktif yönetmenler kimler?
- Tür dağılımı nasıl? Birden fazla tür etiketli içerikleri nasıl sayarız?
- En kısa/en uzun filmler hangileri? Diziler için ortalama sezon sayısı?

## Bulgular

- Netflix son yıllarda **film**'den çok **dizi** eklemeye başlamış (özellikle 2018 sonrası)
- ABD, Hindistan ve İngiltere üçlüsü içerik üretiminde başı çekiyor — ama **Güney Kore** son yıllarda ciddi yükseliş gösteriyor
- Türkiye'de üretilen içerik sayısı azımsanmayacak kadar yüksek
- "International Movies" en yaygın tür etiketi — Netflix'in global stratejisinin yansıması
- TV Show'ların **%70'inden fazlası sadece 1 sezon** — kısa süreli içerik trendi belirgin

## Neden zorlandım?

Birkaç şey vardı:

**1. `listed_in` sütunu** virgülle ayrılmış birden fazla tür içeriyordu: *"Dramas, International Movies, Romantic Movies"*. Bunu `str.split` + `explode` ile parçalamak gerekiyordu ama her başlığı sayım yaparken birden fazla kez saymamak için dikkatli olmak gerekti.

**2. `date_added` sütunu** stringdi (`"September 25, 2021"` gibi) ve bazı satırlarda eksikti. `pd.to_datetime` ile dönüştürürken `errors='coerce'` kullanmayı buradan öğrendim.

**3. `duration` sütunu** filmler için `"90 min"`, diziler için `"2 Seasons"` formatındaydı. İki farklı veri tipini aynı sütunda tutmak kötü tasarım — bunu film/dizi için ayrı sütunlara böldüm.

**4. `country` sütunu** da çoklu değerli: *"United States, Canada"*. Aynı `explode` numarası burada da işe yaradı.

## Kullandığım araçlar

- pandas (esas mücadele alanı — string işlemleri, explode, groupby)
- matplotlib, seaborn

## Çalıştırmak için

```bash
pip install -r requirements.txt
python src/generate_data.py
python src/analysis.py
```

## Not

Bu projeye başlarken "EDA basittir, tabloya bakıp grafik çiziyoruz" diye düşünüyordum. Veriyi temizlemek için harcadığım zaman, asıl analizden **3-4 kat fazlaydı**. Gerçek dünyada veri analistinin zamanının %80'i temizlikte geçiyormuş — sebebini canlı yaşadım.

Bir de pandas'ta **`explode()`** fonksiyonunu bu projede ilk kez kullandım, hayatımı kurtardı. Liste içeren bir hücreyi otomatik olarak ayrı satırlara açıyor — `listed_in` ve `country` için mükemmel.

## Author

Nisa Kaya — [github.com/nisakayaa](https://github.com/nisakayaa)
