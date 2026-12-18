"""مولّد تلقائياً — مكتبة contributors_txt لـ APL.

مكتبة contributors_txt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية contributors_txt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONTRIBUTORS_TXT_FUNCS = {
    "كونتربيوترز_إنشاء_كونتينت_أضف_تيمس": "contributors_txt.create_content.add_teams",
    "كونتربيوترز_إنشاء_كونتينت_أضف_كونتريبوتورس": "contributors_txt.create_content.add_contributors",
    "كونتربيوترز_إنشاء_كونتينت_إنشاء_كونتينت": "contributors_txt.create_content.create_content",
    "كونتربيوترز_إنشاء_كونتينت_بيرسون_شاولد_بي_شون": "contributors_txt.create_content.person_should_be_shown",
    "كونتربيوترز_إنشاء_كونتينت_جلب_تيم_هيدير": "contributors_txt.create_content.get_team_header",
    "كونتربيوترز_إنشاء_كونتينت_جلب_تيمس": "contributors_txt.create_content.get_teams",
    "كونتربيوترز_إنشاء_كونتينت_سطر_فور_بيرسون": "contributors_txt.create_content.line_for_person",
    "كونتربيوترز_ابي_إنشاء_كونتريبوتورس_تكست": "contributors_txt.api.create_contributors_txt",
    "كونتربيوترز_الياسيس_جلب_الياسيس": "contributors_txt.aliases.get_aliases",
    "كونتربيوترز_الياسيس_جلب_جديد_الياسيس": "contributors_txt.aliases.get_new_aliases",
    "كونتربيوترز_الياسيس_ساف_ميرجيد_الياسيس": "contributors_txt.aliases.save_merged_aliases",
    "كونتربيوترز_الياسيس_فرّغ_نورماليزيد_الياسيس": "contributors_txt.aliases.dump_normalized_aliases",
    "كونتربيوترز_جيت_بيرسونس_فروم_شورتلوج": "contributors_txt.git.persons_from_shortlog",
    "كونتربيوترز_جيت_جلب_شورتلوج_اوتبوت": "contributors_txt.git.get_shortlog_output",
    "كونتربيوترز_جيت_شورتلوج_نتيجة": "contributors_txt.git.ShortlogResult",
    "كونتربيوترز_جيت_هل_بوت": "contributors_txt.git.is_bot",
    "كونتربيوترز_حدّث_كونتينت_حدّث_تيمس": "contributors_txt.update_content.update_teams",
    "كونتربيوترز_حدّث_كونتينت_حدّث_كونتينت": "contributors_txt.update_content.update_content",
    "كونتربيوترز_دوكومينت_بارس": "contributors_txt.document.parse",
    "كونتربيوترز_دوكومينت_دوكومينت": "contributors_txt.document.Document",
    "كونتربيوترز_دوكومينت_دوكومينت_أضف_سيكتيون": "contributors_txt.document.Document.add_section",
    "كونتربيوترز_دوكومينت_دوكومينت_ريندير": "contributors_txt.document.Document.render",
    "كونتربيوترز_دوكومينت_دوكومينت_سيكتيون": "contributors_txt.document.Document.section",
    "كونتربيوترز_دوكومينت_دوكومينت_ينتريس": "contributors_txt.document.Document.entries",
    "كونتربيوترز_دوكومينت_سيكتيون": "contributors_txt.document.Section",
    "كونتربيوترز_دوكومينت_ينتري": "contributors_txt.document.Entry",
    "كونتربيوترز_دوكومينت_ينتري_أضف_ميل_بعد_اسم": "contributors_txt.document.Entry.add_mail_after_name",
    "كونتربيوترز_دوكومينت_ينتري_مطابقات_اسم": "contributors_txt.document.Entry.matches_name",
    "كونتربيوترز_كلي_أضف_افتراضي_ارجومينتس": "contributors_txt.cli.add_default_arguments",
    "كونتربيوترز_كلي_بارس_ارجس": "contributors_txt.cli.parse_args",
    "كونتربيوترز_كلي_ضبط_تسجيل": "contributors_txt.cli.set_logging",
    "كونتربيوترز_موديل_الياس": "contributors_txt.model.Alias",
    "كونتربيوترز_موديل_بيرسون": "contributors_txt.model.Person",
    "كونتربيوترز_نورماليز_مين": "contributors_txt.normalize.main",
    "كونتربيوترز_نورماليز_نورماليز_كونفيجوراتيون": "contributors_txt.normalize.normalize_configuration",
    "كونتربيوترز_يكستراكت_كومينت_مين": "contributors_txt.extract_comment.main",
    "كونتربيوترز_يكستراكت_كومينت_يكستراكت_كومينت": "contributors_txt.extract_comment.extract_comment",
}

CONTRIBUTORS_TXT_CONSTS = {
    "كونتربيوترز_إنشاء_كونتينت_TYPE_تشيكينج": "contributors_txt.create_content.TYPE_CHECKING",
    "كونتربيوترز_إنشاء_كونتينت_افتراضي_TEAM_ROLE": "contributors_txt.create_content.DEFAULT_TEAM_ROLE",
    "كونتربيوترز_الياسيس_TYPE_تشيكينج": "contributors_txt.aliases.TYPE_CHECKING",
    "كونتربيوترز_الياسيس_افتراضي_TEAM_ROLE": "contributors_txt.aliases.DEFAULT_TEAM_ROLE",
    "كونتربيوترز_جيت_افتراضي_TEAM_ROLE": "contributors_txt.git.DEFAULT_TEAM_ROLE",
    "كونتربيوترز_حدّث_كونتينت_TYPE_تشيكينج": "contributors_txt.update_content.TYPE_CHECKING",
    "كونتربيوترز_كلي_افتراضي_كونتريبوتور_PATH": "contributors_txt.cli.DEFAULT_CONTRIBUTOR_PATH",
    "كونتربيوترز_كونست_افتراضي_TEAM_ROLE": "contributors_txt.const.DEFAULT_TEAM_ROLE",
    "كونتربيوترز_كونست_افتراضي_كونتريبوتور_PATH": "contributors_txt.const.DEFAULT_CONTRIBUTOR_PATH",
    "كونتربيوترز_نورماليز_TYPE_تشيكينج": "contributors_txt.normalize.TYPE_CHECKING",
    "كونتربيوترز_يكستراكت_كومينت_افتراضي_TEAM_ROLE": "contributors_txt.extract_comment.DEFAULT_TEAM_ROLE",
    "كونتربيوترز_يكستراكت_كومينت_افتراضي_كونتريبوتور_PATH": "contributors_txt.extract_comment.DEFAULT_CONTRIBUTOR_PATH",
}

IMPORT_MODULES = ['contributors_txt', 'contributors_txt.aliases', 'contributors_txt.api', 'contributors_txt.cli', 'contributors_txt.const', 'contributors_txt.create_content', 'contributors_txt.document', 'contributors_txt.extract_comment', 'contributors_txt.git', 'contributors_txt.model', 'contributors_txt.normalize', 'contributors_txt.update_content']
IMPORT_CHECK = r"(?<![\w.])(?:contributors_txt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONTRIBUTORS_TXT_HELP = [
    "# contributors_txt - مكتبة contributors_txt للغة APL",
]

_CONTRIBUTORS_TXT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _contributors_txt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONTRIBUTORS_TXT_CONSTS:
        return CONTRIBUTORS_TXT_CONSTS[word]
    if word in CONTRIBUTORS_TXT_FUNCS:
        return CONTRIBUTORS_TXT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONTRIBUTORS_TXT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONTRIBUTORS_TXT_TOKEN.sub(_contributors_txt_replace, text)
