"""مولّد تلقائياً — مكتبة lingualabpy لـ APL.

مكتبة lingualabpy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lingualabpy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LINGUALABPY_FUNCS = {
    "لينجوالابي_اوديو_تريمينج_يكستراكت_اوديو": "lingualabpy.audio.triming.extract_audio",
    "لينجوالابي_اوديو_ميتريكس_ميسور_بيتش": "lingualabpy.audio.metrics.measure_pitch",
    "لينجوالابي_اوديو_ميتريكس_ميسور_فورمانتس": "lingualabpy.audio.metrics.measure_formants",
    "لينجوالابي_بلوت_دراو_بيتش": "lingualabpy.plot.draw_pitch",
    "لينجوالابي_بلوت_دراو_سبيكتروجرام": "lingualabpy.plot.draw_spectrogram",
    "لينجوالابي_تولس_بيانات_ميرج_بارتيسيبانتس_إلى_دف": "lingualabpy.tools.data.merge_participants_to_df",
    "لينجوالابي_تولس_بيانات_ونتشانجيبل_قاموس": "lingualabpy.tools.data.UnchangeableDict",
    "لينجوالابي_تولس_ينتيرفال_احذف_وفيرلاب": "lingualabpy.tools.interval.remove_overlap",
    "لينجوالابي_تولس_ينتيرفال_هل_وفيرلاب": "lingualabpy.tools.interval.is_overlap",
    "لينجوالابي_تولس_ينتيرفال_ينتيرفال_إلى_قائمة": "lingualabpy.tools.interval.interval_to_list",
    "لينجوالابي_تولس_ينتيرفال_ينتيرفالس_ماسكينج": "lingualabpy.tools.interval.intervals_masking",
    "لينجوالابي_نص_بارسير_بارس_ويويثوردس": "lingualabpy.text.parser.parse_waywithwords",
    "لينجوالابي_نص_تيكستجريد_يكستراكت_ينتيرفالس": "lingualabpy.text.textgrid.extract_intervals",
    "لينجوالابي_نيورويماجينج_هكب_كونيكتوم_كونيكتوم": "lingualabpy.neuroimaging.hcp_connectome.Connectome",
    "لينجوالابي_نيورويماجينج_هكب_كونيكتوم_كونيكتوم_ساف_تيميسيريس": "lingualabpy.neuroimaging.hcp_connectome.Connectome.save_timeseries",
    "لينجوالابي_نيورويماجينج_هكب_كونيكتوم_كونيكتوم_ساف_ريبورت": "lingualabpy.neuroimaging.hcp_connectome.Connectome.save_report",
    "لينجوالابي_نيورويماجينج_هكب_كونيكتوم_كونيكتوم_ساف_كونيكتوم": "lingualabpy.neuroimaging.hcp_connectome.Connectome.save_connectome",
    "لينجوالابي_نيورويماجينج_هكب_كونيكتوم_كونيكتوم_ساف_كونيكتوم_فيشير_ز": "lingualabpy.neuroimaging.hcp_connectome.Connectome.save_connectome_fisher_z",
    "لينجوالابي_نيورويماجينج_هكب_كونيكتوم_كونيكتوم_ماك_اوتبوت_فولدير": "lingualabpy.neuroimaging.hcp_connectome.Connectome.make_output_folder",
    "لينجوالابي_نيورويماجينج_هكب_كونيكتوم_كونيكتوم_هكب_2025": "lingualabpy.neuroimaging.hcp_connectome.ConnectomeHcp2025",
    "لينجوالابي_يو_اقرأ_اوديو": "lingualabpy.io.read_audio",
    "لينجوالابي_يو_اقرأ_تيكستجريد": "lingualabpy.io.read_textgrid",
    "لينجوالابي_يو_اقرأ_جسون": "lingualabpy.io.read_json",
    "لينجوالابي_يو_اقرأ_دوكس": "lingualabpy.io.read_docx",
    "لينجوالابي_يو_اكتب_جسون": "lingualabpy.io.write_json",
}

LINGUALABPY_CONSTS = {
}

IMPORT_MODULES = ['lingualabpy', 'lingualabpy.audio.metrics', 'lingualabpy.audio.triming', 'lingualabpy.io', 'lingualabpy.neuroimaging.hcp_connectome', 'lingualabpy.plot', 'lingualabpy.text.parser', 'lingualabpy.text.textgrid', 'lingualabpy.tools.data', 'lingualabpy.tools.interval']
IMPORT_CHECK = r"(?<![\w.])(?:lingualabpy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LINGUALABPY_HELP = [
    "# lingualabpy - مكتبة lingualabpy للغة APL",
]

_LINGUALABPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lingualabpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LINGUALABPY_CONSTS:
        return LINGUALABPY_CONSTS[word]
    if word in LINGUALABPY_FUNCS:
        return LINGUALABPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LINGUALABPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LINGUALABPY_TOKEN.sub(_lingualabpy_replace, text)
