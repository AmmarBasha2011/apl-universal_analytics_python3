# مكتبة universal_analytics_python3 للغة APL

مكتبة universal_analytics للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `universal_analytics`.

## التثبيت

```
عمار مكتبة تحميل universal_analytics_python3
```

أو من داخل مشروعك:

```apl
استورد universal_analytics
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `universal_analytics`، فلازم تكون متسطبة:

```
pip install universal-analytics-python3
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 33، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ونيفيرسال_اناليتيكس_تراكير_تراكير` | `universal_analytics.tracker.Tracker` | دالة |
| `ونيفيرسال_اناليتيكس_تراكير_تراكير_استهلك_خيارات` | `universal_analytics.tracker.Tracker.consume_options` | دالة |
| `ونيفيرسال_اناليتيكس_تراكير_تراكير_الياس` | `universal_analytics.tracker.Tracker.alias` | دالة |
| `ونيفيرسال_اناليتيكس_تراكير_تراكير_بيلود` | `universal_analytics.tracker.Tracker.payload` | دالة |
| `ونيفيرسال_اناليتيكس_تراكير_تراكير_سيند` | `universal_analytics.tracker.Tracker.send` | دالة |
| `ونيفيرسال_اناليتيكس_تراكير_تراكير_ضبط` | `universal_analytics.tracker.Tracker.set` | دالة |
| `ونيفيرسال_اناليتيكس_تراكير_تراكير_ضبط_تيميستامب` | `universal_analytics.tracker.Tracker.set_timestamp` | دالة |
| `ونيفيرسال_اناليتيكس_تراكير_تراكير_كويرك_باراميتير` | `universal_analytics.tracker.Tracker.coerceParameter` | دالة |
| `ونيفيرسال_اناليتيكس_تراكير_تراكير_هيتيم` | `universal_analytics.tracker.Tracker.hittime` | دالة |
| `ونيفيرسال_اناليتيكس_تراكير_جينيرات_ويد` | `universal_analytics.tracker.generate_uuid` | دالة |
| `ونيفيرسال_اناليتيكس_تراكير_ساف_ونيكود` | `universal_analytics.tracker.safe_unicode` | دالة |
| `ونيفيرسال_اناليتيكس_تراكير_وقت` | `universal_analytics.tracker.Time` | دالة |
| `ونيفيرسال_اناليتيكس_تراكير_وقت_إلى_ونيكس` | `universal_analytics.tracker.Time.to_unix` | دالة |
| `ونيفيرسال_اناليتيكس_تراكير_وقت_فروم_ونيكس` | `universal_analytics.tracker.Time.from_unix` | دالة |
| `ونيفيرسال_اناليتيكس_تراكير_وقت_ميليسيكوندس_وفسيت` | `universal_analytics.tracker.Time.milliseconds_offset` | دالة |
| `ونيفيرسال_اناليتيكس_ريكويستس_HTTP_باتش_ريكويست` | `universal_analytics.requests.HTTPBatchRequest` | دالة |
| `ونيفيرسال_اناليتيكس_ريكويستس_HTTP_باتش_ريكويست_أغلق` | `universal_analytics.requests.HTTPBatchRequest.close` | دالة |
| `ونيفيرسال_اناليتيكس_ريكويستس_HTTP_باتش_ريكويست_ريسيت` | `universal_analytics.requests.HTTPBatchRequest.reset` | دالة |
| `ونيفيرسال_اناليتيكس_ريكويستس_HTTP_باتش_ريكويست_سيند` | `universal_analytics.requests.HTTPBatchRequest.send` | دالة |
| `ونيفيرسال_اناليتيكس_ريكويستس_HTTP_ريكويست` | `universal_analytics.requests.HTTPRequest` | دالة |
| `ونيفيرسال_اناليتيكس_ريكويستس_HTTP_ريكويست_أغلق` | `universal_analytics.requests.HTTPRequest.close` | دالة |
| `ونيفيرسال_اناليتيكس_ريكويستس_HTTP_ريكويست_سيند` | `universal_analytics.requests.HTTPRequest.send` | دالة |
| `ونيفيرسال_اناليتيكس_ريكويستس_أساس_HTTP_ريكويست` | `universal_analytics.requests.BaseHTTPRequest` | دالة |
| `ونيفيرسال_اناليتيكس_ريكويستس_أساس_HTTP_ريكويست_أغلق` | `universal_analytics.requests.BaseHTTPRequest.close` | دالة |
| `ونيفيرسال_اناليتيكس_ريكويستس_أساس_HTTP_ريكويست_سيند` | `universal_analytics.requests.BaseHTTPRequest.send` | دالة |
| `ونيفيرسال_اناليتيكس_ريكويستس_اسينك_HTTP_باتش_ريكويست` | `universal_analytics.requests.AsyncHTTPBatchRequest` | دالة |
| `ونيفيرسال_اناليتيكس_ريكويستس_اسينك_HTTP_باتش_ريكويست_أغلق` | `universal_analytics.requests.AsyncHTTPBatchRequest.close` | دالة |
| `ونيفيرسال_اناليتيكس_ريكويستس_اسينك_HTTP_باتش_ريكويست_ريسيت` | `universal_analytics.requests.AsyncHTTPBatchRequest.reset` | دالة |
| `ونيفيرسال_اناليتيكس_ريكويستس_اسينك_HTTP_باتش_ريكويست_سيند` | `universal_analytics.requests.AsyncHTTPBatchRequest.send` | دالة |
| `ونيفيرسال_اناليتيكس_ريكويستس_اسينك_HTTP_ريكويست` | `universal_analytics.requests.AsyncHTTPRequest` | دالة |
| `ونيفيرسال_اناليتيكس_ريكويستس_اسينك_HTTP_ريكويست_أغلق` | `universal_analytics.requests.AsyncHTTPRequest.close` | دالة |
| `ونيفيرسال_اناليتيكس_ريكويستس_اسينك_HTTP_ريكويست_سيند` | `universal_analytics.requests.AsyncHTTPRequest.send` | دالة |
| `ونيفيرسال_اناليتيكس_ريكويستس_ينكود_بيلود` | `universal_analytics.requests.encode_payload` | دالة |
| `ونيفيرسال_اناليتيكس_تراكير_MAX_EC_LISTS` | `universal_analytics.tracker.MAX_EC_LISTS` | ثابت |
| `ونيفيرسال_اناليتيكس_تراكير_MAX_EC_برودوكتس` | `universal_analytics.tracker.MAX_EC_PRODUCTS` | ثابت |
| `ونيفيرسال_اناليتيكس_تراكير_MAX_EC_بروموتيونس` | `universal_analytics.tracker.MAX_EC_PROMOTIONS` | ثابت |
| `ونيفيرسال_اناليتيكس_تراكير_MAX_كوستوم_ديفينيتيونس` | `universal_analytics.tracker.MAX_CUSTOM_DEFINITIONS` | ثابت |
