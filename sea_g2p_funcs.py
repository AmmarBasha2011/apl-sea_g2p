"""مولّد تلقائياً — مكتبة sea_g2p لـ APL.

مكتبة sea_g2p للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sea_g2p، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SEA_G2P_FUNCS = {
    "سي_ج_2_ب_بيبيلين_SEA_بيبيلين": "sea_g2p.pipeline.SEAPipeline",
    "سي_ج_2_ب_بيبيلين_SEA_بيبيلين_شغّل": "sea_g2p.pipeline.SEAPipeline.run",
    "سي_ج_2_ب_ج_2_ب_G2P": "sea_g2p.g2p.G2P",
    "سي_ج_2_ب_ج_2_ب_G2P_فونيميز_باتش": "sea_g2p.g2p.G2P.phonemize_batch",
    "سي_ج_2_ب_ج_2_ب_G2P_كونفيرت": "sea_g2p.g2p.G2P.convert",
    "سي_ج_2_ب_سي_ج_2_ب_رس_بونك_نورم": "sea_g2p.sea_g2p_rs.punc_norm",
    "سي_ج_2_ب_نورماليزير_نورماليزير": "sea_g2p.normalizer.Normalizer",
    "سي_ج_2_ب_نورماليزير_نورماليزير_اوديت": "sea_g2p.normalizer.Normalizer.audit",
    "سي_ج_2_ب_نورماليزير_نورماليزير_نورماليز": "sea_g2p.normalizer.Normalizer.normalize",
    "سي_ج_2_ب_نورماليزير_نورماليزير_نورماليز_باتش": "sea_g2p.normalizer.Normalizer.normalize_batch",
}

SEA_G2P_CONSTS = {
}

IMPORT_MODULES = ['sea_g2p', 'sea_g2p.g2p', 'sea_g2p.normalizer', 'sea_g2p.pipeline', 'sea_g2p.sea_g2p_rs']
IMPORT_CHECK = r"(?<![\w.])(?:sea_g2p)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SEA_G2P_HELP = [
    "# sea_g2p - مكتبة sea_g2p للغة APL",
]

_SEA_G2P_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sea_g2p_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SEA_G2P_CONSTS:
        return SEA_G2P_CONSTS[word]
    if word in SEA_G2P_FUNCS:
        return SEA_G2P_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SEA_G2P_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SEA_G2P_TOKEN.sub(_sea_g2p_replace, text)
