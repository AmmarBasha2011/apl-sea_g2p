# مكتبة sea_g2p للغة APL

مكتبة sea_g2p للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sea_g2p`.

## التثبيت

```
عمار مكتبة تحميل sea_g2p
```

أو من داخل مشروعك:

```apl
استورد sea_g2p
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sea_g2p`، فلازم تكون متسطبة:

```
pip install sea-g2p
```

## الكلمات اللي بتضيفها

**10 عنصراً عربياً** (الدوال: 10، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سي_ج_2_ب_بيبيلين_SEA_بيبيلين` | `sea_g2p.pipeline.SEAPipeline` | دالة |
| `سي_ج_2_ب_بيبيلين_SEA_بيبيلين_شغّل` | `sea_g2p.pipeline.SEAPipeline.run` | دالة |
| `سي_ج_2_ب_ج_2_ب_G2P` | `sea_g2p.g2p.G2P` | دالة |
| `سي_ج_2_ب_ج_2_ب_G2P_فونيميز_باتش` | `sea_g2p.g2p.G2P.phonemize_batch` | دالة |
| `سي_ج_2_ب_ج_2_ب_G2P_كونفيرت` | `sea_g2p.g2p.G2P.convert` | دالة |
| `سي_ج_2_ب_سي_ج_2_ب_رس_بونك_نورم` | `sea_g2p.sea_g2p_rs.punc_norm` | دالة |
| `سي_ج_2_ب_نورماليزير_نورماليزير` | `sea_g2p.normalizer.Normalizer` | دالة |
| `سي_ج_2_ب_نورماليزير_نورماليزير_اوديت` | `sea_g2p.normalizer.Normalizer.audit` | دالة |
| `سي_ج_2_ب_نورماليزير_نورماليزير_نورماليز` | `sea_g2p.normalizer.Normalizer.normalize` | دالة |
| `سي_ج_2_ب_نورماليزير_نورماليزير_نورماليز_باتش` | `sea_g2p.normalizer.Normalizer.normalize_batch` | دالة |
