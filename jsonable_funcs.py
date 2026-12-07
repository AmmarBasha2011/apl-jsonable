"""مولّد تلقائياً — مكتبة jsonable لـ APL.

مكتبة jsonable للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsonable، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSONABLE_FUNCS = {
    "جسونابل_جسونابل_JSO_نابل": "jsonable.jsonable.JSONable",
    "جسونابل_جسونابل_JSO_نابل_إلى_جسون": "jsonable.jsonable.JSONable.to_json",
    "جسونابل_جسونابل_JSO_نابل_فروم_جسون": "jsonable.jsonable.JSONable.from_json",
    "جسونابل_جسونابل_مجرد_JSO_نابل": "jsonable.jsonable.AbstractJSONable",
    "جسونابل_جسونابل_مجرد_JSO_نابل_إلى_جسون": "jsonable.jsonable.AbstractJSONable.to_json",
    "جسونابل_جسونابل_مجرد_JSO_نابل_جلب": "jsonable.jsonable.AbstractJSONable.get",
    "جسونابل_جسونابل_مجرد_JSO_نابل_ريجيستير": "jsonable.jsonable.AbstractJSONable.register",
    "جسونابل_جسونابل_مجرد_JSO_نابل_فروم_جسون": "jsonable.jsonable.AbstractJSONable.from_json",
    "جسونابل_سيلف_كونستروكتور_سيلف_كونستروكتور": "jsonable.self_constructor.SelfConstructor",
    "جسونابل_سيلف_كونستروكتور_سيلف_كونستروكتور_ينيتياليز": "jsonable.self_constructor.SelfConstructor.initialize",
    "جسونابل_فونكتيونس_إلى_جسون": "jsonable.functions.to_json",
    "جسونابل_نوع_أساس": "jsonable.type.Base",
    "جسونابل_نوع_أساس_إلى_جسون": "jsonable.type.Base.to_json",
    "جسونابل_نوع_أساس_جلب": "jsonable.type.Base.get",
    "جسونابل_نوع_أساس_ريجيستير": "jsonable.type.Base.register",
    "جسونابل_نوع_أساس_فروم_جسون": "jsonable.type.Base.from_json",
    "جسونابل_نوع_نوع": "jsonable.type.Type",
    "جسونابل_نوع_نوع_إلى_جسون": "jsonable.type.Type.to_json",
    "جسونابل_نوع_نوع_فروم_جسون": "jsonable.type.Type.from_json",
    "جسونابل_ينستانك_سلوتس_ريبر": "jsonable.instance.slots_repr",
    "جسونابل_ينستانك_سلوتس_عناصر": "jsonable.instance.slots_items",
    "جسونابل_ينستانك_سلوتس_قيم": "jsonable.instance.slots_values",
    "جسونابل_ينستانك_سلوتس_مفاتيح": "jsonable.instance.slots_keys",
    "جسونابل_ينستانك_سيمبل_ريبر": "jsonable.instance.simple_repr",
    "جسونابل_ينستانك_فريد": "jsonable.instance.unique",
}

JSONABLE_CONSTS = {
    "جسونابل_جسونابل_مجرد_JSO_نابل_CLASS_NAME_KEY": "jsonable.jsonable.AbstractJSONable.CLASS_NAME_KEY",
    "جسونابل_نوع_أساس_CLASS_NAME_KEY": "jsonable.type.Base.CLASS_NAME_KEY",
}

IMPORT_MODULES = ['jsonable', 'jsonable.functions', 'jsonable.instance', 'jsonable.jsonable', 'jsonable.self_constructor', 'jsonable.type']
IMPORT_CHECK = r"(?<![\w.])(?:jsonable)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSONABLE_HELP = [
    "# jsonable - مكتبة jsonable للغة APL",
]

_JSONABLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsonable_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSONABLE_CONSTS:
        return JSONABLE_CONSTS[word]
    if word in JSONABLE_FUNCS:
        return JSONABLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSONABLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSONABLE_TOKEN.sub(_jsonable_replace, text)
