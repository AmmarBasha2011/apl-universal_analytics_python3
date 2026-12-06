"""مولّد تلقائياً — مكتبة universal_analytics_python3 لـ APL.

مكتبة universal_analytics للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية universal_analytics، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UNIVERSAL_ANALYTICS_PYTHON3_FUNCS = {
    "ونيفيرسال_اناليتيكس_تراكير_تراكير": "universal_analytics.tracker.Tracker",
    "ونيفيرسال_اناليتيكس_تراكير_تراكير_استهلك_خيارات": "universal_analytics.tracker.Tracker.consume_options",
    "ونيفيرسال_اناليتيكس_تراكير_تراكير_الياس": "universal_analytics.tracker.Tracker.alias",
    "ونيفيرسال_اناليتيكس_تراكير_تراكير_بيلود": "universal_analytics.tracker.Tracker.payload",
    "ونيفيرسال_اناليتيكس_تراكير_تراكير_سيند": "universal_analytics.tracker.Tracker.send",
    "ونيفيرسال_اناليتيكس_تراكير_تراكير_ضبط": "universal_analytics.tracker.Tracker.set",
    "ونيفيرسال_اناليتيكس_تراكير_تراكير_ضبط_تيميستامب": "universal_analytics.tracker.Tracker.set_timestamp",
    "ونيفيرسال_اناليتيكس_تراكير_تراكير_كويرك_باراميتير": "universal_analytics.tracker.Tracker.coerceParameter",
    "ونيفيرسال_اناليتيكس_تراكير_تراكير_هيتيم": "universal_analytics.tracker.Tracker.hittime",
    "ونيفيرسال_اناليتيكس_تراكير_جينيرات_ويد": "universal_analytics.tracker.generate_uuid",
    "ونيفيرسال_اناليتيكس_تراكير_ساف_ونيكود": "universal_analytics.tracker.safe_unicode",
    "ونيفيرسال_اناليتيكس_تراكير_وقت": "universal_analytics.tracker.Time",
    "ونيفيرسال_اناليتيكس_تراكير_وقت_إلى_ونيكس": "universal_analytics.tracker.Time.to_unix",
    "ونيفيرسال_اناليتيكس_تراكير_وقت_فروم_ونيكس": "universal_analytics.tracker.Time.from_unix",
    "ونيفيرسال_اناليتيكس_تراكير_وقت_ميليسيكوندس_وفسيت": "universal_analytics.tracker.Time.milliseconds_offset",
    "ونيفيرسال_اناليتيكس_ريكويستس_HTTP_باتش_ريكويست": "universal_analytics.requests.HTTPBatchRequest",
    "ونيفيرسال_اناليتيكس_ريكويستس_HTTP_باتش_ريكويست_أغلق": "universal_analytics.requests.HTTPBatchRequest.close",
    "ونيفيرسال_اناليتيكس_ريكويستس_HTTP_باتش_ريكويست_ريسيت": "universal_analytics.requests.HTTPBatchRequest.reset",
    "ونيفيرسال_اناليتيكس_ريكويستس_HTTP_باتش_ريكويست_سيند": "universal_analytics.requests.HTTPBatchRequest.send",
    "ونيفيرسال_اناليتيكس_ريكويستس_HTTP_ريكويست": "universal_analytics.requests.HTTPRequest",
    "ونيفيرسال_اناليتيكس_ريكويستس_HTTP_ريكويست_أغلق": "universal_analytics.requests.HTTPRequest.close",
    "ونيفيرسال_اناليتيكس_ريكويستس_HTTP_ريكويست_سيند": "universal_analytics.requests.HTTPRequest.send",
    "ونيفيرسال_اناليتيكس_ريكويستس_أساس_HTTP_ريكويست": "universal_analytics.requests.BaseHTTPRequest",
    "ونيفيرسال_اناليتيكس_ريكويستس_أساس_HTTP_ريكويست_أغلق": "universal_analytics.requests.BaseHTTPRequest.close",
    "ونيفيرسال_اناليتيكس_ريكويستس_أساس_HTTP_ريكويست_سيند": "universal_analytics.requests.BaseHTTPRequest.send",
    "ونيفيرسال_اناليتيكس_ريكويستس_اسينك_HTTP_باتش_ريكويست": "universal_analytics.requests.AsyncHTTPBatchRequest",
    "ونيفيرسال_اناليتيكس_ريكويستس_اسينك_HTTP_باتش_ريكويست_أغلق": "universal_analytics.requests.AsyncHTTPBatchRequest.close",
    "ونيفيرسال_اناليتيكس_ريكويستس_اسينك_HTTP_باتش_ريكويست_ريسيت": "universal_analytics.requests.AsyncHTTPBatchRequest.reset",
    "ونيفيرسال_اناليتيكس_ريكويستس_اسينك_HTTP_باتش_ريكويست_سيند": "universal_analytics.requests.AsyncHTTPBatchRequest.send",
    "ونيفيرسال_اناليتيكس_ريكويستس_اسينك_HTTP_ريكويست": "universal_analytics.requests.AsyncHTTPRequest",
    "ونيفيرسال_اناليتيكس_ريكويستس_اسينك_HTTP_ريكويست_أغلق": "universal_analytics.requests.AsyncHTTPRequest.close",
    "ونيفيرسال_اناليتيكس_ريكويستس_اسينك_HTTP_ريكويست_سيند": "universal_analytics.requests.AsyncHTTPRequest.send",
    "ونيفيرسال_اناليتيكس_ريكويستس_ينكود_بيلود": "universal_analytics.requests.encode_payload",
}

UNIVERSAL_ANALYTICS_PYTHON3_CONSTS = {
    "ونيفيرسال_اناليتيكس_تراكير_MAX_EC_LISTS": "universal_analytics.tracker.MAX_EC_LISTS",
    "ونيفيرسال_اناليتيكس_تراكير_MAX_EC_برودوكتس": "universal_analytics.tracker.MAX_EC_PRODUCTS",
    "ونيفيرسال_اناليتيكس_تراكير_MAX_EC_بروموتيونس": "universal_analytics.tracker.MAX_EC_PROMOTIONS",
    "ونيفيرسال_اناليتيكس_تراكير_MAX_كوستوم_ديفينيتيونس": "universal_analytics.tracker.MAX_CUSTOM_DEFINITIONS",
}

IMPORT_MODULES = ['universal_analytics', 'universal_analytics.requests', 'universal_analytics.tracker']
IMPORT_CHECK = r"(?<![\w.])(?:universal_analytics)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UNIVERSAL_ANALYTICS_PYTHON3_HELP = [
    "# universal_analytics_python3 - مكتبة universal_analytics للغة APL",
]

_UNIVERSAL_ANALYTICS_PYTHON3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _universal_analytics_python3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UNIVERSAL_ANALYTICS_PYTHON3_CONSTS:
        return UNIVERSAL_ANALYTICS_PYTHON3_CONSTS[word]
    if word in UNIVERSAL_ANALYTICS_PYTHON3_FUNCS:
        return UNIVERSAL_ANALYTICS_PYTHON3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UNIVERSAL_ANALYTICS_PYTHON3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UNIVERSAL_ANALYTICS_PYTHON3_TOKEN.sub(_universal_analytics_python3_replace, text)
