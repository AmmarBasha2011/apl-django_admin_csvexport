"""مولّد تلقائياً — مكتبة django_admin_csvexport لـ APL.

مكتبة csvexport للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية csvexport، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_ADMIN_CSVEXPORT_FUNCS = {
    "كسفيكسبورت_ابس_كسفيكسبورت_إعداد": "csvexport.apps.CsvexportConfig",
    "كسفيكسبورت_فورمس_CSV_فورمات_فورم": "csvexport.forms.CSVFormatForm",
    "كسفيكسبورت_فورمس_CSV_فيلدس_فورم": "csvexport.forms.CSVFieldsForm",
    "كسفيكسبورت_فورمس_CSV_فيلدس_فورم_كلين": "csvexport.forms.CSVFieldsForm.clean",
    "كسفيكسبورت_فورمس_تشيكبوكس_سيليكت_كل": "csvexport.forms.CheckboxSelectAll",
    "كسفيكسبورت_فورمس_فريد_فورم": "csvexport.forms.UniqueForm",
}

DJANGO_ADMIN_CSVEXPORT_CONSTS = {
    "كسفيكسبورت_فورمس_CSV_فيلدس_فورم_ERR_MSG": "csvexport.forms.CSVFieldsForm.ERR_MSG",
}

IMPORT_MODULES = ['csvexport', 'csvexport.apps', 'csvexport.forms']
IMPORT_CHECK = r"(?<![\w.])(?:csvexport)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_ADMIN_CSVEXPORT_HELP = [
    "# django_admin_csvexport - مكتبة csvexport للغة APL",
]

_DJANGO_ADMIN_CSVEXPORT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_admin_csvexport_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_ADMIN_CSVEXPORT_CONSTS:
        return DJANGO_ADMIN_CSVEXPORT_CONSTS[word]
    if word in DJANGO_ADMIN_CSVEXPORT_FUNCS:
        return DJANGO_ADMIN_CSVEXPORT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_ADMIN_CSVEXPORT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_ADMIN_CSVEXPORT_TOKEN.sub(_django_admin_csvexport_replace, text)
