"""مولّد تلقائياً — مكتبة acmdrunner لـ APL.

مكتبة acmdrunner للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية acmdrunner، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ACMDRUNNER_FUNCS = {
    "اكمدرونير_ديسباتشير_كوماند_ديسباتشير": "acmdrunner.dispatcher.CommandDispatcher",
    "اكمدرونير_ديسباتشير_كوماند_ديسباتشير_ريجيستير_كوماند": "acmdrunner.dispatcher.CommandDispatcher.register_command",
    "اكمدرونير_ديسباتشير_كوماند_ديسباتشير_قائمة_كل_كوماندس": "acmdrunner.dispatcher.CommandDispatcher.list_all_commands",
    "اكمدرونير_ديسباتشير_كوماند_ديسباتشير_هل_ريجيستيريد": "acmdrunner.dispatcher.CommandDispatcher.is_registered",
    "اكمدرونير_ديسباتشير_كوماند_ديسباتشير_يكسيكوت_كوماند": "acmdrunner.dispatcher.CommandDispatcher.execute_command",
    "اكمدرونير_لودير_حمّل_كوماندس_فروم_ديريكتوري": "acmdrunner.loader.load_commands_from_directory",
    "اكمدرونير_لودير_لودير": "acmdrunner.loader.Loader",
    "اكمدرونير_لودير_لودير_حمّل_فروم_باكاج": "acmdrunner.loader.Loader.load_from_package",
    "اكمدرونير_لودير_لودير_حمّل_فروم_ديريكتوري": "acmdrunner.loader.Loader.load_from_directory",
    "اكمدرونير_يكسيبتيونس_أساس_استثناء": "acmdrunner.exceptions.BaseException",
    "اكمدرونير_يكسيبتيونس_كوماند_الريدي_ريجيستيريد_استثناء": "acmdrunner.exceptions.CommandAlreadyRegisteredException",
    "اكمدرونير_يكسيبتيونس_كوماند_نوت_ريجيستيريد_استثناء": "acmdrunner.exceptions.CommandNotRegisteredException",
    "اكمدرونير_يكسيبتيونس_يمبورت_مودول_خطأ_استثناء": "acmdrunner.exceptions.ImportModuleErrorException",
}

ACMDRUNNER_CONSTS = {
}

IMPORT_MODULES = ['acmdrunner', 'acmdrunner.dispatcher', 'acmdrunner.exceptions', 'acmdrunner.loader']
IMPORT_CHECK = r"(?<![\w.])(?:acmdrunner)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ACMDRUNNER_HELP = [
    "# acmdrunner - مكتبة acmdrunner للغة APL",
]

_ACMDRUNNER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _acmdrunner_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ACMDRUNNER_CONSTS:
        return ACMDRUNNER_CONSTS[word]
    if word in ACMDRUNNER_FUNCS:
        return ACMDRUNNER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ACMDRUNNER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ACMDRUNNER_TOKEN.sub(_acmdrunner_replace, text)
