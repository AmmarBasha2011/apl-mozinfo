"""مولّد تلقائياً — مكتبة mozinfo لـ APL.

مكتبة mozinfo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mozinfo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOZINFO_FUNCS = {
    "موزينفو_بلاتفورمينفو_اندرويد_ابي_إلى_وس_فيرسيون": "mozinfo.platforminfo.android_api_to_os_version",
    "موزينفو_بلاتفورمينفو_اندرويد_وس_إلى_ابي_فيرسيون": "mozinfo.platforminfo.android_os_to_api_version",
    "موزينفو_بلاتفورمينفو_بلاتفورم_معلومات": "mozinfo.platforminfo.PlatformInfo",
    "موزينفو_بلاتفورمينفو_بلاتفورم_معلومات_إلى_قاموس": "mozinfo.platforminfo.PlatformInfo.to_dict",
    "موزينفو_بلاتفورمينفو_بلاتفورم_معلومات_جلب_فاريانت_بيانات": "mozinfo.platforminfo.PlatformInfo.get_variant_data",
    "موزينفو_بلاتفورمينفو_بلاتفورم_معلومات_جلب_فاريانت_شرط": "mozinfo.platforminfo.PlatformInfo.get_variant_condition",
    "موزينفو_بلاتفورمينفو_بلاتفورم_معلومات_فروم_قاموس": "mozinfo.platforminfo.PlatformInfo.from_dict",
    "موزينفو_موزينفو_اوتبوت_إلى_ملف": "mozinfo.mozinfo.output_to_file",
    "موزينفو_موزينفو_جد_اند_حدّث_فروم_جسون": "mozinfo.mozinfo.find_and_update_from_json",
    "موزينفو_موزينفو_حدّث": "mozinfo.mozinfo.update",
    "موزينفو_موزينفو_سانيتيز": "mozinfo.mozinfo.sanitize",
    "موزينفو_موزينفو_مين": "mozinfo.mozinfo.main",
    "موزينفو_نص_فيرسيون_نص_فيرسيون": "mozinfo.string_version.StringVersion",
}

MOZINFO_CONSTS = {
    "موزينفو_موزينفو_PR_SET_سيكومب": "mozinfo.mozinfo.PR_SET_SECCOMP",
    "موزينفو_موزينفو_سيكومب_MODE_صفّي": "mozinfo.mozinfo.SECCOMP_MODE_FILTER",
}

IMPORT_MODULES = ['mozinfo', 'mozinfo.mozinfo', 'mozinfo.platforminfo', 'mozinfo.string_version']
IMPORT_CHECK = r"(?<![\w.])(?:mozinfo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOZINFO_HELP = [
    "# mozinfo - مكتبة mozinfo للغة APL",
]

_MOZINFO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mozinfo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOZINFO_CONSTS:
        return MOZINFO_CONSTS[word]
    if word in MOZINFO_FUNCS:
        return MOZINFO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOZINFO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOZINFO_TOKEN.sub(_mozinfo_replace, text)
