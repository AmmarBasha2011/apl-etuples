"""مولّد تلقائياً — مكتبة etuples لـ APL.

مكتبة etuples للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية etuples، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ETUPLES_FUNCS = {
    "يتوبليس_ديسباتش_ابلي_تسلسل": "etuples.dispatch.apply_Sequence",
    "يتوبليس_ديسباتش_ابلي_يكسبريسيون_صف": "etuples.dispatch.apply_ExpressionTuple",
    "يتوبليس_كور_ترامبولين_يفال": "etuples.core.trampoline_eval",
    "يتوبليس_كور_كود_زوج": "etuples.core.KwdPair",
    "يتوبليس_كور_يجنوريد_جينيراتور": "etuples.core.IgnoredGenerator",
    "يتوبليس_كور_يكسبريسيون_صف": "etuples.core.ExpressionTuple",
    "يتوبليس_كور_ينفاليد_يكسبريسيون": "etuples.core.InvalidExpression",
}

ETUPLES_CONSTS = {
}

IMPORT_MODULES = ['etuples', 'etuples.core', 'etuples.dispatch']
IMPORT_CHECK = r"(?<![\w.])(?:etuples)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ETUPLES_HELP = [
    "# etuples - مكتبة etuples للغة APL",
]

_ETUPLES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _etuples_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ETUPLES_CONSTS:
        return ETUPLES_CONSTS[word]
    if word in ETUPLES_FUNCS:
        return ETUPLES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ETUPLES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ETUPLES_TOKEN.sub(_etuples_replace, text)
