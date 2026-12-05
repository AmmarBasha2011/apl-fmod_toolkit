"""مولّد تلقائياً — مكتبة fmod_toolkit لـ APL.

مكتبة fmod_toolkit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fmod_toolkit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FMOD_TOOLKIT_FUNCS = {
    "فمود_تولكيت_فمود_جلب_بيفموديكس_سيستيم_ينستانك": "fmod_toolkit.fmod.get_pyfmodex_system_instance",
    "فمود_تولكيت_فمود_راو_إلى_واف": "fmod_toolkit.fmod.raw_to_wav",
    "فمود_تولكيت_فمود_ساوند_إلى_واف": "fmod_toolkit.fmod.sound_to_wav",
    "فمود_تولكيت_فمود_سوبساوند_إلى_واف": "fmod_toolkit.fmod.subsound_to_wav",
    "فمود_تولكيت_فمود_كونفيرت_بكم_عشري_إلى_بكم_صحيح_16": "fmod_toolkit.fmod.convert_pcm_float_to_pcm_int16",
    "فمود_تولكيت_يمبورتير_جلب_فمود_مسار_فور_إعداد": "fmod_toolkit.importer.get_fmod_path_for_config",
    "فمود_تولكيت_يمبورتير_جلب_فمود_مسار_فور_سيستيم": "fmod_toolkit.importer.get_fmod_path_for_system",
    "فمود_تولكيت_يمبورتير_يمبورت_بيفموديكس": "fmod_toolkit.importer.import_pyfmodex",
}

FMOD_TOOLKIT_CONSTS = {
    "فمود_تولكيت_فمود_TYPE_تشيكينج": "fmod_toolkit.fmod.TYPE_CHECKING",
    "فمود_تولكيت_يمبورتير_TYPE_تشيكينج": "fmod_toolkit.importer.TYPE_CHECKING",
}

IMPORT_MODULES = ['fmod_toolkit', 'fmod_toolkit.fmod', 'fmod_toolkit.importer']
IMPORT_CHECK = r"(?<![\w.])(?:fmod_toolkit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FMOD_TOOLKIT_HELP = [
    "# fmod_toolkit - مكتبة fmod_toolkit للغة APL",
]

_FMOD_TOOLKIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fmod_toolkit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FMOD_TOOLKIT_CONSTS:
        return FMOD_TOOLKIT_CONSTS[word]
    if word in FMOD_TOOLKIT_FUNCS:
        return FMOD_TOOLKIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FMOD_TOOLKIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FMOD_TOOLKIT_TOKEN.sub(_fmod_toolkit_replace, text)
