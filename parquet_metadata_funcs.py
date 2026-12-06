"""مولّد تلقائياً — مكتبة parquet_metadata لـ APL.

مكتبة parquet_metadata للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية parquet_metadata، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PARQUET_METADATA_FUNCS = {
    "باركويت_ميتاداتا_باركويت_ميتاداتا_فرّغ": "parquet_metadata.parquet_metadata.dump",
    "باركويت_ميتاداتا_باركويت_ميتاداتا_فرّغ_رو_جمّع": "parquet_metadata.parquet_metadata.dump_row_group",
    "باركويت_ميتاداتا_باركويت_ميتاداتا_فرّغ_كولومن": "parquet_metadata.parquet_metadata.dump_column",
    "باركويت_ميتاداتا_باركويت_ميتاداتا_فرّغ_ملف": "parquet_metadata.parquet_metadata.dump_file",
    "باركويت_ميتاداتا_باركويت_ميتاداتا_مين": "parquet_metadata.parquet_metadata.main",
    "باركويت_ميتاداتا_تيست_باركويت_ميتاداتا_تيست_سموك_تيست": "parquet_metadata.test_parquet_metadata.test_smoke_test",
}

PARQUET_METADATA_CONSTS = {
}

IMPORT_MODULES = ['parquet_metadata', 'parquet_metadata.parquet_metadata', 'parquet_metadata.test_parquet_metadata']
IMPORT_CHECK = r"(?<![\w.])(?:parquet_metadata)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PARQUET_METADATA_HELP = [
    "# parquet_metadata - مكتبة parquet_metadata للغة APL",
]

_PARQUET_METADATA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _parquet_metadata_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PARQUET_METADATA_CONSTS:
        return PARQUET_METADATA_CONSTS[word]
    if word in PARQUET_METADATA_FUNCS:
        return PARQUET_METADATA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PARQUET_METADATA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PARQUET_METADATA_TOKEN.sub(_parquet_metadata_replace, text)
