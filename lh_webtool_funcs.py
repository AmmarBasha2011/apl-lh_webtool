"""مولّد تلقائياً — مكتبة lh_webtool لـ APL.

مكتبة lh_webtool للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lh_webtool، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LH_WEBTOOL_FUNCS = {
    "له_ويبتول_بلي_يماج_ويب_تاسك_ماناجير": "lh_webtool.play_image_web.TaskManager",
    "له_ويبتول_بلي_يماج_ويب_تاسك_ماناجير_ديسبلي_تاسك": "lh_webtool.play_image_web.TaskManager.display_task",
    "له_ويبتول_بلي_يماج_ويب_تاسك_ماناجير_كونفيرم_رد_نداء": "lh_webtool.play_image_web.TaskManager.confirm_callback",
    "له_ويبتول_بلي_يماج_ويب_جلب_لوكال_يب": "lh_webtool.play_image_web.get_local_ip",
    "له_ويبتول_بلي_يماج_ويب_سيرف_يماج": "lh_webtool.play_image_web.serve_image",
    "له_ويبتول_بلي_يماج_ويب_فهرس": "lh_webtool.play_image_web.index",
    "له_ويبتول_بلي_يماج_ويب_مين": "lh_webtool.play_image_web.main",
    "له_ويبتول_كراولير_كراولير": "lh_webtool.crawler.Crawler",
    "له_ويبتول_كراولير_كراولير_بارس_ورل": "lh_webtool.crawler.Crawler.parse_url",
    "له_ويبتول_كراولير_كراولير_تشيك_ورل": "lh_webtool.crawler.Crawler.check_url",
    "له_ويبتول_كراولير_كراولير_دونلود": "lh_webtool.crawler.Crawler.download",
    "له_ويبتول_كراولير_كراولير_كراول": "lh_webtool.crawler.Crawler.crawl",
    "له_ويبتول_كراولير_مين": "lh_webtool.crawler.main",
    "له_ويبتول_هف_دونلود_دونلود": "lh_webtool.hf_download.download",
    "له_ويبتول_هف_دونلود_مين": "lh_webtool.hf_download.main",
}

LH_WEBTOOL_CONSTS = {
}

IMPORT_MODULES = ['lh_webtool', 'lh_webtool.crawler', 'lh_webtool.hf_download', 'lh_webtool.play_image_web']
IMPORT_CHECK = r"(?<![\w.])(?:lh_webtool)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LH_WEBTOOL_HELP = [
    "# lh_webtool - مكتبة lh_webtool للغة APL",
]

_LH_WEBTOOL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lh_webtool_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LH_WEBTOOL_CONSTS:
        return LH_WEBTOOL_CONSTS[word]
    if word in LH_WEBTOOL_FUNCS:
        return LH_WEBTOOL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LH_WEBTOOL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LH_WEBTOOL_TOKEN.sub(_lh_webtool_replace, text)
