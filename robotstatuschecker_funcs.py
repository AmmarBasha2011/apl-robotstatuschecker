"""مولّد تلقائياً — مكتبة robotstatuschecker لـ APL.

مكتبة robotstatuschecker للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية robotstatuschecker، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROBOTSTATUSCHECKER_FUNCS = {
    "روبوتستاتوستشيكير_أساس_تشيكير": "robotstatuschecker.BaseChecker",
    "روبوتستاتوستشيكير_بروسيس_اوتبوت": "robotstatuschecker.process_output",
    "روبوتستاتوستشيكير_تشيك_وك": "robotstatuschecker.CheckOk",
    "روبوتستاتوستشيكير_ستاتوس_اند_ميساج_تشيكير": "robotstatuschecker.StatusAndMessageChecker",
    "روبوتستاتوستشيكير_ستاتوس_اند_ميساج_تشيكير_تشيك": "robotstatuschecker.StatusAndMessageChecker.check",
    "روبوتستاتوستشيكير_ستاتوس_تشيكير": "robotstatuschecker.StatusChecker",
    "روبوتستاتوستشيكير_ستاتوس_تشيكير_تشيك": "robotstatuschecker.StatusChecker.check",
    "روبوتستاتوستشيكير_ستاتوس_تشيكير_فيسيت_تيست": "robotstatuschecker.StatusChecker.visit_test",
    "روبوتستاتوستشيكير_ستاتوس_تشيكير_فيسيت_كيورد": "robotstatuschecker.StatusChecker.visit_keyword",
    "روبوتستاتوستشيكير_سجل_ميساج_تشيكير": "robotstatuschecker.LogMessageChecker",
    "روبوتستاتوستشيكير_سجل_ميساج_تشيكير_تشيك": "robotstatuschecker.LogMessageChecker.check",
    "روبوتستاتوستشيكير_نوت_فاوند": "robotstatuschecker.NotFound",
    "روبوتستاتوستشيكير_يكسبيكتيد": "robotstatuschecker.Expected",
    "روبوتستاتوستشيكير_يكسبيكتيد_سجل": "robotstatuschecker.ExpectedLog",
    "روبوتستاتوستشيكير_ينفاليد_وساج": "robotstatuschecker.InvalidUsage",
}

ROBOTSTATUSCHECKER_CONSTS = {
}

IMPORT_MODULES = ['robotstatuschecker']
IMPORT_CHECK = r"(?<![\w.])(?:robotstatuschecker)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROBOTSTATUSCHECKER_HELP = [
    "# robotstatuschecker - مكتبة robotstatuschecker للغة APL",
]

_ROBOTSTATUSCHECKER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _robotstatuschecker_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROBOTSTATUSCHECKER_CONSTS:
        return ROBOTSTATUSCHECKER_CONSTS[word]
    if word in ROBOTSTATUSCHECKER_FUNCS:
        return ROBOTSTATUSCHECKER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROBOTSTATUSCHECKER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROBOTSTATUSCHECKER_TOKEN.sub(_robotstatuschecker_replace, text)
