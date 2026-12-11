"""مولّد تلقائياً — مكتبة promb لـ APL.

مكتبة promb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية promb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PROMB_FUNCS = {
    "برومب_بارسينج_بارس_بدب_اتومس": "promb.parsing.parse_pdb_atoms",
    "برومب_بارسينج_بارس_فاستا": "promb.parsing.parse_fasta",
    "برومب_بارسينج_كرر_سيكوينسيس": "promb.parsing.iterate_sequences",
    "برومب_دب_أضف_ويلدكارد": "promb.db.add_wildcard",
    "برومب_دب_برومب_DB": "promb.db.PrombDB",
    "برومب_دب_برومب_DB_تشوب_تسلسل_بيبتيديس": "promb.db.PrombDB.chop_seq_peptides",
    "برومب_دب_برومب_DB_جد_بوينت_موتانت_بيبتيديس": "promb.db.PrombDB.find_point_mutant_peptides",
    "برومب_دب_برومب_DB_جد_بوينت_موتانت_بيبتيديس_تكرار": "promb.db.PrombDB.find_point_mutant_peptides_iter",
    "برومب_دب_برومب_DB_جد_بوينت_موتانت_سيقس": "promb.db.PrombDB.find_point_mutant_seqs",
    "برومب_دب_برومب_DB_جد_بيبتيد_ساورسيس": "promb.db.PrombDB.find_peptide_sources",
    "برومب_دب_برومب_DB_جد_بيبتيديس_ماتشينج_تيمبلات": "promb.db.PrombDB.find_peptides_matching_template",
    "برومب_دب_برومب_DB_جد_بيبتيديس_ماتشينج_ديستريبوتيون": "promb.db.PrombDB.find_peptides_matching_distribution",
    "برومب_دب_برومب_DB_جد_تريبل_موتانت_سيقس": "promb.db.PrombDB.find_triple_mutant_seqs",
    "برومب_دب_برومب_DB_جد_داوبل_موتانت_بيبتيديس": "promb.db.PrombDB.find_double_mutant_peptides",
    "برومب_دب_برومب_DB_جد_داوبل_موتانت_بيبتيديس_تكرار": "promb.db.PrombDB.find_double_mutant_peptides_iter",
    "برومب_دب_برومب_DB_جد_داوبل_موتانت_سيقس": "promb.db.PrombDB.find_double_mutant_seqs",
    "برومب_دب_برومب_DB_جد_نيريست_بيبتيديس": "promb.db.PrombDB.find_nearest_peptides",
    "برومب_دب_برومب_DB_سوجيست_بوينت_موتانت_كانديداتيس": "promb.db.PrombDB.suggest_point_mutant_candidates",
    "برومب_دب_برومب_DB_سوجيست_تريبل_موتانت_كانديداتيس": "promb.db.PrombDB.suggest_triple_mutant_candidates",
    "برومب_دب_برومب_DB_سوجيست_داوبل_موتانت_كانديداتيس": "promb.db.PrombDB.suggest_double_mutant_candidates",
    "برومب_دب_برومب_DB_كومبوت_بسم": "promb.db.PrombDB.compute_pssm",
    "برومب_دب_برومب_DB_كومبوت_بوسيتيونال_ليكيليهود": "promb.db.PrombDB.compute_positional_likelihood",
    "برومب_دب_برومب_DB_كومبوت_بيبتيد_كونتينت": "promb.db.PrombDB.compute_peptide_content",
    "برومب_دب_برومب_DB_كومبوت_بيبتيد_ويس_موتاتيونس": "promb.db.PrombDB.compute_peptide_wise_mutations",
    "برومب_دب_برومب_DB_كومبوت_متوسط_موتاتيونس": "promb.db.PrombDB.compute_average_mutations",
    "برومب_دب_برومب_DB_يحتوي": "promb.db.PrombDB.contains",
    "برومب_دب_برومب_DB_يحتوي_ور_بوينت_موتانت": "promb.db.PrombDB.contains_or_point_mutant",
    "برومب_دب_برومب_DB_يحتوي_ور_داوبل_موتانت": "promb.db.PrombDB.contains_or_double_mutant",
    "برومب_دب_ينيت_دب": "promb.db.init_db",
    "برومب_فورماتينج_ار_سيميلار": "promb.formatting.are_similar",
    "برومب_فورماتينج_برينت_نيريست": "promb.formatting.print_nearest",
    "برومب_فورماتينج_مقطع_قائمة": "promb.formatting.chunk_list",
    "برومب_كلي_شغّل_اند_ساف": "promb.cli.run_and_save",
    "برومب_كلي_شغّل_برومب": "promb.cli.run_promb",
    "برومب_كلي_شغّل_وسيس": "promb.cli.run_oasis",
    "برومب_كلي_مين": "promb.cli.main",
    "برومب_نيتمهك_بارس_نيتمهك_اوتبوت_تال": "promb.netmhc.parse_netmhc_output_tall",
    "برومب_نيتمهك_بارس_نيتمهك_اوتبوت_ويد": "promb.netmhc.parse_netmhc_output_wide",
    "برومب_نيتمهك_بريديكت_نيتمهك_توب_رانكس": "promb.netmhc.predict_netmhc_top_ranks",
    "برومب_نيتمهك_شغّل_نيتمهك": "promb.netmhc.run_netmhc",
}

PROMB_CONSTS = {
    "برومب_دب_HUMAN_OASIS_DB_PATH": "promb.db.HUMAN_OASIS_DB_PATH",
    "برومب_دب_HUMAN_ريفيرينك_DB_PATH": "promb.db.HUMAN_REFERENCE_DB_PATH",
    "برومب_دب_HUMAN_سويسبروت_DB_PATH": "promb.db.HUMAN_SWISSPROT_DB_PATH",
    "برومب_دب_HUMAN_سويسبروت_HIGH_PLDDT_DB_PATH": "promb.db.HUMAN_SWISSPROT_HIGH_PLDDT_DB_PATH",
    "برومب_دب_بسيودوبروب_يبسيلون": "promb.db.PSEUDOPROB_EPSILON",
}

IMPORT_MODULES = ['promb', 'promb.cli', 'promb.db', 'promb.formatting', 'promb.netmhc', 'promb.parsing']
IMPORT_CHECK = r"(?<![\w.])(?:promb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PROMB_HELP = [
    "# promb - مكتبة promb للغة APL",
]

_PROMB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _promb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PROMB_CONSTS:
        return PROMB_CONSTS[word]
    if word in PROMB_FUNCS:
        return PROMB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PROMB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PROMB_TOKEN.sub(_promb_replace, text)
