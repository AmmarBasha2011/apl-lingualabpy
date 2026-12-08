# مكتبة lingualabpy للغة APL

مكتبة lingualabpy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `lingualabpy`.

## التثبيت

```
عمار مكتبة تحميل lingualabpy
```

أو من داخل مشروعك:

```apl
استورد lingualabpy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `lingualabpy`، فلازم تكون متسطبة:

```
pip install lingualabpy
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 25، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لينجوالابي_اوديو_تريمينج_يكستراكت_اوديو` | `lingualabpy.audio.triming.extract_audio` | دالة |
| `لينجوالابي_اوديو_ميتريكس_ميسور_بيتش` | `lingualabpy.audio.metrics.measure_pitch` | دالة |
| `لينجوالابي_اوديو_ميتريكس_ميسور_فورمانتس` | `lingualabpy.audio.metrics.measure_formants` | دالة |
| `لينجوالابي_بلوت_دراو_بيتش` | `lingualabpy.plot.draw_pitch` | دالة |
| `لينجوالابي_بلوت_دراو_سبيكتروجرام` | `lingualabpy.plot.draw_spectrogram` | دالة |
| `لينجوالابي_تولس_بيانات_ميرج_بارتيسيبانتس_إلى_دف` | `lingualabpy.tools.data.merge_participants_to_df` | دالة |
| `لينجوالابي_تولس_بيانات_ونتشانجيبل_قاموس` | `lingualabpy.tools.data.UnchangeableDict` | دالة |
| `لينجوالابي_تولس_ينتيرفال_احذف_وفيرلاب` | `lingualabpy.tools.interval.remove_overlap` | دالة |
| `لينجوالابي_تولس_ينتيرفال_هل_وفيرلاب` | `lingualabpy.tools.interval.is_overlap` | دالة |
| `لينجوالابي_تولس_ينتيرفال_ينتيرفال_إلى_قائمة` | `lingualabpy.tools.interval.interval_to_list` | دالة |
| `لينجوالابي_تولس_ينتيرفال_ينتيرفالس_ماسكينج` | `lingualabpy.tools.interval.intervals_masking` | دالة |
| `لينجوالابي_نص_بارسير_بارس_ويويثوردس` | `lingualabpy.text.parser.parse_waywithwords` | دالة |
| `لينجوالابي_نص_تيكستجريد_يكستراكت_ينتيرفالس` | `lingualabpy.text.textgrid.extract_intervals` | دالة |
| `لينجوالابي_نيورويماجينج_هكب_كونيكتوم_كونيكتوم` | `lingualabpy.neuroimaging.hcp_connectome.Connectome` | دالة |
| `لينجوالابي_نيورويماجينج_هكب_كونيكتوم_كونيكتوم_ساف_تيميسيريس` | `lingualabpy.neuroimaging.hcp_connectome.Connectome.save_timeseries` | دالة |
| `لينجوالابي_نيورويماجينج_هكب_كونيكتوم_كونيكتوم_ساف_ريبورت` | `lingualabpy.neuroimaging.hcp_connectome.Connectome.save_report` | دالة |
| `لينجوالابي_نيورويماجينج_هكب_كونيكتوم_كونيكتوم_ساف_كونيكتوم` | `lingualabpy.neuroimaging.hcp_connectome.Connectome.save_connectome` | دالة |
| `لينجوالابي_نيورويماجينج_هكب_كونيكتوم_كونيكتوم_ساف_كونيكتوم_فيشير_ز` | `lingualabpy.neuroimaging.hcp_connectome.Connectome.save_connectome_fisher_z` | دالة |
| `لينجوالابي_نيورويماجينج_هكب_كونيكتوم_كونيكتوم_ماك_اوتبوت_فولدير` | `lingualabpy.neuroimaging.hcp_connectome.Connectome.make_output_folder` | دالة |
| `لينجوالابي_نيورويماجينج_هكب_كونيكتوم_كونيكتوم_هكب_2025` | `lingualabpy.neuroimaging.hcp_connectome.ConnectomeHcp2025` | دالة |
| `لينجوالابي_يو_اقرأ_اوديو` | `lingualabpy.io.read_audio` | دالة |
| `لينجوالابي_يو_اقرأ_تيكستجريد` | `lingualabpy.io.read_textgrid` | دالة |
| `لينجوالابي_يو_اقرأ_جسون` | `lingualabpy.io.read_json` | دالة |
| `لينجوالابي_يو_اقرأ_دوكس` | `lingualabpy.io.read_docx` | دالة |
| `لينجوالابي_يو_اكتب_جسون` | `lingualabpy.io.write_json` | دالة |
