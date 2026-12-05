"""مولّد تلقائياً — مكتبة probablepeople لـ APL.

مكتبة probablepeople للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية probablepeople، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PROBABLEPEOPLE_FUNCS = {
    "بروبابليبيوبل_بارس": "probablepeople.parse",
    "بروبابليبيوبل_تاج": "probablepeople.tag",
    "بروبابليبيوبل_توكين_فيتوريس": "probablepeople.tokenFeatures",
    "بروبابليبيوبل_توكينس_2_فيتوريس": "probablepeople.tokens2features",
    "بروبابليبيوبل_توكينيز": "probablepeople.tokenize",
    "بروبابليبيوبل_ديجيتس": "probablepeople.digits",
    "بروبابليبيوبل_ريبيتيد_لابيل_خطأ": "probablepeople.RepeatedLabelError",
    "بروبابليبيوبل_فويل_راتيو": "probablepeople.vowelRatio",
    "بروبابليبيوبل_نجرامس": "probablepeople.ngrams",
}

PROBABLEPEOPLE_CONSTS = {
    "بروبابليبيوبل_GROUP_LABEL": "probablepeople.GROUP_LABEL",
    "بروبابليبيوبل_MODEL_FILE": "probablepeople.MODEL_FILE",
    "بروبابليبيوبل_بارينت_LABEL": "probablepeople.PARENT_LABEL",
    "بروبابليبيوبل_ريبيتيد_لابيل_خطأ_DOCS_URL": "probablepeople.RepeatedLabelError.DOCS_URL",
    "بروبابليبيوبل_ريبيتيد_لابيل_خطأ_REPO_URL": "probablepeople.RepeatedLabelError.REPO_URL",
}

IMPORT_MODULES = ['probablepeople']
IMPORT_CHECK = r"(?<![\w.])(?:probablepeople)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PROBABLEPEOPLE_HELP = [
    "# probablepeople - مكتبة probablepeople للغة APL",
]

_PROBABLEPEOPLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _probablepeople_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PROBABLEPEOPLE_CONSTS:
        return PROBABLEPEOPLE_CONSTS[word]
    if word in PROBABLEPEOPLE_FUNCS:
        return PROBABLEPEOPLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PROBABLEPEOPLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PROBABLEPEOPLE_TOKEN.sub(_probablepeople_replace, text)
