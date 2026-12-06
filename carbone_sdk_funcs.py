"""مولّد تلقائياً — مكتبة carbone_sdk لـ APL.

مكتبة carbone_sdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية carbone_sdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CARBONE_SDK_FUNCS = {
    "كاربون_سدك_كاربون_سدك_كاربون_SDK": "carbone_sdk.carbone_sdk.CarboneSDK",
    "كاربون_سدك_كاربون_سدك_كاربون_SDK_أضف_تيمبلات": "carbone_sdk.carbone_sdk.CarboneSDK.add_template",
    "كاربون_سدك_كاربون_سدك_كاربون_SDK_احذف_تيمبلات": "carbone_sdk.carbone_sdk.CarboneSDK.delete_template",
    "كاربون_سدك_كاربون_سدك_كاربون_SDK_جلب_تيمبلات": "carbone_sdk.carbone_sdk.CarboneSDK.get_template",
    "كاربون_سدك_كاربون_سدك_كاربون_SDK_جلب_ريبورت": "carbone_sdk.carbone_sdk.CarboneSDK.get_report",
    "كاربون_سدك_كاربون_سدك_كاربون_SDK_جلب_ريبورت_اسم_فروم_هيدير": "carbone_sdk.carbone_sdk.CarboneSDK.get_report_name_from_header",
    "كاربون_سدك_كاربون_سدك_كاربون_SDK_جلب_ستاتوس": "carbone_sdk.carbone_sdk.CarboneSDK.get_status",
    "كاربون_سدك_كاربون_سدك_كاربون_SDK_جينيرات_تيمبلات_يد": "carbone_sdk.carbone_sdk.CarboneSDK.generate_template_id",
    "كاربون_سدك_كاربون_سدك_كاربون_SDK_ريندير": "carbone_sdk.carbone_sdk.CarboneSDK.render",
    "كاربون_سدك_كاربون_سدك_كاربون_SDK_ريندير_ريبورت": "carbone_sdk.carbone_sdk.CarboneSDK.render_report",
    "كاربون_سدك_كاربون_سدك_كاربون_SDK_ضبط_ابي_فيرسيون": "carbone_sdk.carbone_sdk.CarboneSDK.set_api_version",
    "كاربون_سدك_كاربون_سدك_كاربون_SDK_ضبط_ابي_ورل": "carbone_sdk.carbone_sdk.CarboneSDK.set_api_url",
    "كاربون_سدك_كاربون_سدك_كاربون_SDK_ضبط_اكسيس_توكين": "carbone_sdk.carbone_sdk.CarboneSDK.set_access_token",
    "كاربون_سدك_كاربون_سدك_كاربون_SDK_ضبط_مهلة": "carbone_sdk.carbone_sdk.CarboneSDK.set_timeout",
}

CARBONE_SDK_CONSTS = {
}

IMPORT_MODULES = ['carbone_sdk', 'carbone_sdk.carbone_sdk']
IMPORT_CHECK = r"(?<![\w.])(?:carbone_sdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CARBONE_SDK_HELP = [
    "# carbone_sdk - مكتبة carbone_sdk للغة APL",
]

_CARBONE_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _carbone_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CARBONE_SDK_CONSTS:
        return CARBONE_SDK_CONSTS[word]
    if word in CARBONE_SDK_FUNCS:
        return CARBONE_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CARBONE_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CARBONE_SDK_TOKEN.sub(_carbone_sdk_replace, text)
