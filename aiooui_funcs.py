"""مولّد تلقائياً — مكتبة aiooui لـ APL.

مكتبة aiooui للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiooui، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOOUI_FUNCS = {
    "يوي_OUI_ماناجير": "aiooui.OUIManager",
    "يوي_OUI_ماناجير_اسينك_حمّل": "aiooui.OUIManager.async_load",
    "يوي_OUI_ماناجير_جلب_فيندور": "aiooui.OUIManager.get_vendor",
    "يوي_اسينك_حمّل": "aiooui.async_load",
    "يوي_جلب_فيندور": "aiooui.get_vendor",
    "يوي_هل_لوديد": "aiooui.is_loaded",
}

AIOOUI_CONSTS = {
    "يوي_TYPE_تشيكينج": "aiooui.TYPE_CHECKING",
}

IMPORT_MODULES = ['aiooui']
IMPORT_CHECK = r"(?<![\w.])(?:aiooui)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOOUI_HELP = [
    "# aiooui - مكتبة aiooui للغة APL",
]

_AIOOUI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiooui_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOOUI_CONSTS:
        return AIOOUI_CONSTS[word]
    if word in AIOOUI_FUNCS:
        return AIOOUI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOOUI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOOUI_TOKEN.sub(_aiooui_replace, text)
