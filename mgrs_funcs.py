"""مولّد تلقائياً — مكتبة mgrs لـ APL.

مكتبة mgrs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mgrs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MGRS_FUNCS = {
    "مجرس_MGRS": "mgrs.MGRS",
    "مجرس_MGRS_دتودمس": "mgrs.MGRS.ddtodms",
    "مجرس_MGRS_دمستود": "mgrs.MGRS.dmstodd",
    "مجرس_كور_R_تري_خطأ": "mgrs.core.RTreeError",
    "مجرس_كور_TO_ديجريس": "mgrs.core.TO_DEGREES",
    "مجرس_كور_TO_راديانس": "mgrs.core.TO_RADIANS",
    "مجرس_كور_تشيك_خطأ": "mgrs.core.check_error",
    "مجرس_كور_جلب_وارنينجس": "mgrs.core.get_warnings",
    "مجرس_كور_جلب_يرورس": "mgrs.core.get_errors",
    "مجرس_كور_ديبريكاتيد_كلاس_ميتا": "mgrs.core.DeprecatedClassMeta",
}

MGRS_CONSTS = {
}

IMPORT_MODULES = ['mgrs', 'mgrs.core']
IMPORT_CHECK = r"(?<![\w.])(?:mgrs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MGRS_HELP = [
    "# mgrs - مكتبة mgrs للغة APL",
]

_MGRS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mgrs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MGRS_CONSTS:
        return MGRS_CONSTS[word]
    if word in MGRS_FUNCS:
        return MGRS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MGRS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MGRS_TOKEN.sub(_mgrs_replace, text)
