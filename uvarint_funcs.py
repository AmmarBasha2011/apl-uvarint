"""مولّد تلقائياً — مكتبة uvarint لـ APL.

مكتبة uvarint للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية uvarint، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UVARINT_FUNCS = {
    "باي_موجة_ثالثة_ديكود": "uvarint.decode",
    "باي_موجة_ثالثة_ديكوديد": "uvarint.Decoded",
    "باي_موجة_ثالثة_شريحة": "uvarint.Slice",
    "باي_موجة_ثالثة_كوت": "uvarint.cut",
    "باي_موجة_ثالثة_يكسبيكت": "uvarint.expect",
    "باي_موجة_ثالثة_يكسبيكتيد": "uvarint.Expected",
    "باي_موجة_ثالثة_ينكود": "uvarint.encode",
}

UVARINT_CONSTS = {
    "باي_موجة_ثالثة_LIMIT": "uvarint.LIMIT",
}

IMPORT_MODULES = ['uvarint']
IMPORT_CHECK = r"(?<![\w.])(?:uvarint)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UVARINT_HELP = [
    "# uvarint - مكتبة uvarint للغة APL",
]

_UVARINT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _uvarint_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UVARINT_CONSTS:
        return UVARINT_CONSTS[word]
    if word in UVARINT_FUNCS:
        return UVARINT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UVARINT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UVARINT_TOKEN.sub(_uvarint_replace, text)
