# مكتبة promb للغة APL

مكتبة promb للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `promb`.

## التثبيت

```
عمار مكتبة تحميل promb
```

أو من داخل مشروعك:

```apl
استورد promb
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `promb`، فلازم تكون متسطبة:

```
pip install promb
```

## الكلمات اللي بتضيفها

**45 عنصراً عربياً** (الدوال: 40، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `برومب_بارسينج_بارس_بدب_اتومس` | `promb.parsing.parse_pdb_atoms` | دالة |
| `برومب_بارسينج_بارس_فاستا` | `promb.parsing.parse_fasta` | دالة |
| `برومب_بارسينج_كرر_سيكوينسيس` | `promb.parsing.iterate_sequences` | دالة |
| `برومب_دب_أضف_ويلدكارد` | `promb.db.add_wildcard` | دالة |
| `برومب_دب_برومب_DB` | `promb.db.PrombDB` | دالة |
| `برومب_دب_برومب_DB_تشوب_تسلسل_بيبتيديس` | `promb.db.PrombDB.chop_seq_peptides` | دالة |
| `برومب_دب_برومب_DB_جد_بوينت_موتانت_بيبتيديس` | `promb.db.PrombDB.find_point_mutant_peptides` | دالة |
| `برومب_دب_برومب_DB_جد_بوينت_موتانت_بيبتيديس_تكرار` | `promb.db.PrombDB.find_point_mutant_peptides_iter` | دالة |
| `برومب_دب_برومب_DB_جد_بوينت_موتانت_سيقس` | `promb.db.PrombDB.find_point_mutant_seqs` | دالة |
| `برومب_دب_برومب_DB_جد_بيبتيد_ساورسيس` | `promb.db.PrombDB.find_peptide_sources` | دالة |
| `برومب_دب_برومب_DB_جد_بيبتيديس_ماتشينج_تيمبلات` | `promb.db.PrombDB.find_peptides_matching_template` | دالة |
| `برومب_دب_برومب_DB_جد_بيبتيديس_ماتشينج_ديستريبوتيون` | `promb.db.PrombDB.find_peptides_matching_distribution` | دالة |
| `برومب_دب_برومب_DB_جد_تريبل_موتانت_سيقس` | `promb.db.PrombDB.find_triple_mutant_seqs` | دالة |
| `برومب_دب_برومب_DB_جد_داوبل_موتانت_بيبتيديس` | `promb.db.PrombDB.find_double_mutant_peptides` | دالة |
| `برومب_دب_برومب_DB_جد_داوبل_موتانت_بيبتيديس_تكرار` | `promb.db.PrombDB.find_double_mutant_peptides_iter` | دالة |
| `برومب_دب_برومب_DB_جد_داوبل_موتانت_سيقس` | `promb.db.PrombDB.find_double_mutant_seqs` | دالة |
| `برومب_دب_برومب_DB_جد_نيريست_بيبتيديس` | `promb.db.PrombDB.find_nearest_peptides` | دالة |
| `برومب_دب_برومب_DB_سوجيست_بوينت_موتانت_كانديداتيس` | `promb.db.PrombDB.suggest_point_mutant_candidates` | دالة |
| `برومب_دب_برومب_DB_سوجيست_تريبل_موتانت_كانديداتيس` | `promb.db.PrombDB.suggest_triple_mutant_candidates` | دالة |
| `برومب_دب_برومب_DB_سوجيست_داوبل_موتانت_كانديداتيس` | `promb.db.PrombDB.suggest_double_mutant_candidates` | دالة |
| `برومب_دب_برومب_DB_كومبوت_بسم` | `promb.db.PrombDB.compute_pssm` | دالة |
| `برومب_دب_برومب_DB_كومبوت_بوسيتيونال_ليكيليهود` | `promb.db.PrombDB.compute_positional_likelihood` | دالة |
| `برومب_دب_برومب_DB_كومبوت_بيبتيد_كونتينت` | `promb.db.PrombDB.compute_peptide_content` | دالة |
| `برومب_دب_برومب_DB_كومبوت_بيبتيد_ويس_موتاتيونس` | `promb.db.PrombDB.compute_peptide_wise_mutations` | دالة |
| `برومب_دب_برومب_DB_كومبوت_متوسط_موتاتيونس` | `promb.db.PrombDB.compute_average_mutations` | دالة |
| `برومب_دب_برومب_DB_يحتوي` | `promb.db.PrombDB.contains` | دالة |
| `برومب_دب_برومب_DB_يحتوي_ور_بوينت_موتانت` | `promb.db.PrombDB.contains_or_point_mutant` | دالة |
| `برومب_دب_برومب_DB_يحتوي_ور_داوبل_موتانت` | `promb.db.PrombDB.contains_or_double_mutant` | دالة |
| `برومب_دب_ينيت_دب` | `promb.db.init_db` | دالة |
| `برومب_فورماتينج_ار_سيميلار` | `promb.formatting.are_similar` | دالة |
| `برومب_فورماتينج_برينت_نيريست` | `promb.formatting.print_nearest` | دالة |
| `برومب_فورماتينج_مقطع_قائمة` | `promb.formatting.chunk_list` | دالة |
| `برومب_كلي_شغّل_اند_ساف` | `promb.cli.run_and_save` | دالة |
| `برومب_كلي_شغّل_برومب` | `promb.cli.run_promb` | دالة |
| `برومب_كلي_شغّل_وسيس` | `promb.cli.run_oasis` | دالة |
| `برومب_كلي_مين` | `promb.cli.main` | دالة |
| `برومب_نيتمهك_بارس_نيتمهك_اوتبوت_تال` | `promb.netmhc.parse_netmhc_output_tall` | دالة |
| `برومب_نيتمهك_بارس_نيتمهك_اوتبوت_ويد` | `promb.netmhc.parse_netmhc_output_wide` | دالة |
| `برومب_نيتمهك_بريديكت_نيتمهك_توب_رانكس` | `promb.netmhc.predict_netmhc_top_ranks` | دالة |
| `برومب_نيتمهك_شغّل_نيتمهك` | `promb.netmhc.run_netmhc` | دالة |
| `برومب_دب_HUMAN_OASIS_DB_PATH` | `promb.db.HUMAN_OASIS_DB_PATH` | ثابت |
| `برومب_دب_HUMAN_ريفيرينك_DB_PATH` | `promb.db.HUMAN_REFERENCE_DB_PATH` | ثابت |
| `برومب_دب_HUMAN_سويسبروت_DB_PATH` | `promb.db.HUMAN_SWISSPROT_DB_PATH` | ثابت |
| `برومب_دب_HUMAN_سويسبروت_HIGH_PLDDT_DB_PATH` | `promb.db.HUMAN_SWISSPROT_HIGH_PLDDT_DB_PATH` | ثابت |
| `برومب_دب_بسيودوبروب_يبسيلون` | `promb.db.PSEUDOPROB_EPSILON` | ثابت |
