"""مولّد تلقائياً — مكتبة pylint_junit لـ APL.

مكتبة pylint_junit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pylint_junit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYLINT_JUNIT_FUNCS = {
    "بيلينت_جونيت_J_ونيت_ريبورتير": "pylint_junit.JUnitReporter",
    "بيلينت_جونيت_J_ونيت_ريبورتير_ديسبلي_ريبورتس": "pylint_junit.JUnitReporter.display_reports",
    "بيلينت_جونيت_J_ونيت_ريبورتير_ديسبلي_ميساجيس": "pylint_junit.JUnitReporter.display_messages",
    "بيلينت_جونيت_J_ونيت_ريبورتير_عند_أغلق": "pylint_junit.JUnitReporter.on_close",
    "بيلينت_جونيت_J_ونيت_ريبورتير_عند_ضبط_كورينت_مودول": "pylint_junit.JUnitReporter.on_set_current_module",
    "بيلينت_جونيت_J_ونيت_ريبورتير_هاندل_ميساج": "pylint_junit.JUnitReporter.handle_message",
    "بيلينت_جونيت_إلى_ونيكود": "pylint_junit.to_unicode",
    "بيلينت_جونيت_ريجيستير": "pylint_junit.register",
    "بيلينت_جونيت_فيرسيون_جلب_فيرسيون": "pylint_junit.version.get_version",
}

PYLINT_JUNIT_CONSTS = {
    "بيلينت_جونيت_فيرسيون_فيرسيون": "pylint_junit.version.VERSION",
}

IMPORT_MODULES = ['pylint_junit', 'pylint_junit.version']
IMPORT_CHECK = r"(?<![\w.])(?:pylint_junit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYLINT_JUNIT_HELP = [
    "# pylint_junit - مكتبة pylint_junit للغة APL",
]

_PYLINT_JUNIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pylint_junit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYLINT_JUNIT_CONSTS:
        return PYLINT_JUNIT_CONSTS[word]
    if word in PYLINT_JUNIT_FUNCS:
        return PYLINT_JUNIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYLINT_JUNIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYLINT_JUNIT_TOKEN.sub(_pylint_junit_replace, text)
