"""مولّد تلقائياً — مكتبة attrdict3 لـ APL.

مكتبة attrdict للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية attrdict، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ATTRDICT3_FUNCS = {
    "اترديكت_افتراضي_اتر_افتراضي": "attrdict.default.AttrDefault",
    "اترديكت_ديكتيوناري_اتر_قاموس": "attrdict.dictionary.AttrDict",
    "اترديكت_مابينج_اتر_طبّق": "attrdict.mapping.AttrMap",
    "اترديكت_ميرج_ميرج": "attrdict.merge.merge",
    "اترديكت_ميكسينس_اتر": "attrdict.mixins.Attr",
    "اترديكت_ميكسينس_موتابل_اتر": "attrdict.mixins.MutableAttr",
}

ATTRDICT3_CONSTS = {
}

IMPORT_MODULES = ['attrdict', 'attrdict.default', 'attrdict.dictionary', 'attrdict.mapping', 'attrdict.merge', 'attrdict.mixins']
IMPORT_CHECK = r"(?<![\w.])(?:attrdict)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ATTRDICT3_HELP = [
    "# attrdict3 - مكتبة attrdict للغة APL",
]

_ATTRDICT3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _attrdict3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ATTRDICT3_CONSTS:
        return ATTRDICT3_CONSTS[word]
    if word in ATTRDICT3_FUNCS:
        return ATTRDICT3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ATTRDICT3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ATTRDICT3_TOKEN.sub(_attrdict3_replace, text)
