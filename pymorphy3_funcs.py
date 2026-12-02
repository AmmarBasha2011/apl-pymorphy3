"""مولّد تلقائياً — مكتبة pymorphy3 لـ APL.

التحليل الصرفي.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pymorphy3، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYMORPHY3_FUNCS = {
    "باي_مورفي3_اناليزير_بارس": "pymorphy3.analyzer.Parse",
    "باي_مورفي3_اناليزير_بارس_ماك_اجري_ويث_رقم": "pymorphy3.analyzer.Parse.make_agree_with_number",
    "باي_مورفي3_اناليزير_بارس_ينفليكت": "pymorphy3.analyzer.Parse.inflect",
    "باي_مورفي3_اناليزير_بروبابيليتي_يستيماتور": "pymorphy3.analyzer.ProbabilityEstimator",
    "باي_مورفي3_اناليزير_بروبابيليتي_يستيماتور_ابلي_إلى_بارسيس": "pymorphy3.analyzer.ProbabilityEstimator.apply_to_parses",
    "باي_مورفي3_اناليزير_بروبابيليتي_يستيماتور_ابلي_إلى_تاجس": "pymorphy3.analyzer.ProbabilityEstimator.apply_to_tags",
    "باي_مورفي3_اناليزير_لانج_قاموس_مسار": "pymorphy3.analyzer.lang_dict_path",
    "باي_مورفي3_اناليزير_مورف_اناليزير": "pymorphy3.analyzer.MorphAnalyzer",
    "باي_مورفي3_اناليزير_مورف_اناليزير_بارس": "pymorphy3.analyzer.MorphAnalyzer.parse",
    "باي_مورفي3_اناليزير_مورف_اناليزير_تاج": "pymorphy3.analyzer.MorphAnalyzer.tag",
    "باي_مورفي3_اناليزير_مورف_اناليزير_تشوس_ديكتيوناري_مسار": "pymorphy3.analyzer.MorphAnalyzer.choose_dictionary_path",
    "باي_مورفي3_اناليزير_مورف_اناليزير_تشوس_لانجواج": "pymorphy3.analyzer.MorphAnalyzer.choose_language",
    "باي_مورفي3_اناليزير_مورف_اناليزير_تكرار_كنون_كلمة_بارسيس": "pymorphy3.analyzer.MorphAnalyzer.iter_known_word_parses",
    "باي_مورفي3_اناليزير_مورف_اناليزير_جلب_ليكسيم": "pymorphy3.analyzer.MorphAnalyzer.get_lexeme",
    "باي_مورفي3_اناليزير_مورف_اناليزير_سير_2_لات": "pymorphy3.analyzer.MorphAnalyzer.cyr2lat",
    "باي_مورفي3_اناليزير_مورف_اناليزير_كلمة_يس_كنون": "pymorphy3.analyzer.MorphAnalyzer.word_is_known",
    "باي_مورفي3_اناليزير_مورف_اناليزير_لات_2_سير": "pymorphy3.analyzer.MorphAnalyzer.lat2cyr",
    "باي_مورفي3_اناليزير_مورف_اناليزير_نورمال_فورمس": "pymorphy3.analyzer.MorphAnalyzer.normal_forms",
    "باي_مورفي3_تاجسيت_سيريليك_وبينكوربورا_تاج": "pymorphy3.tagset.CyrillicOpencorporaTag",
    "باي_مورفي3_تاجسيت_وبينكوربورا_تاج": "pymorphy3.tagset.OpencorporaTag",
    "باي_مورفي3_تاجسيت_وبينكوربورا_تاج_أضف_جراميميس_إلى_كنون": "pymorphy3.tagset.OpencorporaTag.add_grammemes_to_known",
    "باي_مورفي3_تاجسيت_وبينكوربورا_تاج_جراميم_يس_كنون": "pymorphy3.tagset.OpencorporaTag.grammeme_is_known",
    "باي_مورفي3_تاجسيت_وبينكوربورا_تاج_سير_2_لات": "pymorphy3.tagset.OpencorporaTag.cyr2lat",
    "باي_مورفي3_تاجسيت_وبينكوربورا_تاج_فيكس_رار_كاسيس": "pymorphy3.tagset.OpencorporaTag.fix_rare_cases",
    "باي_مورفي3_تاجسيت_وبينكوربورا_تاج_لات_2_سير": "pymorphy3.tagset.OpencorporaTag.lat2cyr",
    "باي_مورفي3_تاجسيت_وبينكوربورا_تاج_نوميرال_اجريمينت_جراميميس": "pymorphy3.tagset.OpencorporaTag.numeral_agreement_grammemes",
    "باي_مورفي3_تاجسيت_وبينكوربورا_تاج_وبداتيد_جراميميس": "pymorphy3.tagset.OpencorporaTag.updated_grammemes",
    "باي_مورفي3_تاجسيت_وبينكوربورا_تاج_يس_برودوكتيف": "pymorphy3.tagset.OpencorporaTag.is_productive",
    "باي_مورفي3_توكينيزيرس_سيمبل_كلمة_توكينيز": "pymorphy3.tokenizers.simple_word_tokenize",
    "باي_مورفي3_داوج_اسيرت_كان_إنشاء": "pymorphy3.dawg.assert_can_create",
    "باي_مورفي3_داوج_بريديكتيون_سوفيكسيس_DAWG": "pymorphy3.dawg.PredictionSuffixesDAWG",
    "باي_مورفي3_داوج_بيثون_بريفيكس_ماتشير": "pymorphy3.dawg.PythonPrefixMatcher",
    "باي_مورفي3_داوج_بيثون_بريفيكس_ماتشير_بريفيكسيس": "pymorphy3.dawg.PythonPrefixMatcher.prefixes",
    "باي_مورفي3_داوج_بيثون_بريفيكس_ماتشير_يس_بريفيكسيد": "pymorphy3.dawg.PythonPrefixMatcher.is_prefixed",
    "باي_مورفي3_داوج_داوج_بريفيكس_ماتشير": "pymorphy3.dawg.DawgPrefixMatcher",
    "باي_مورفي3_داوج_داوج_بريفيكس_ماتشير_يس_بريفيكسيد": "pymorphy3.dawg.DawgPrefixMatcher.is_prefixed",
    "باي_مورفي3_داوج_كلمات_داوج": "pymorphy3.dawg.WordsDawg",
    "باي_مورفي3_داوج_كونديتيونال_بروب_ديست_DAWG": "pymorphy3.dawg.ConditionalProbDistDAWG",
    "باي_مورفي3_داوج_كونديتيونال_بروب_ديست_DAWG_بروب": "pymorphy3.dawg.ConditionalProbDistDAWG.prob",
    "باي_مورفي3_شابيس_ريستور_كابيتاليزاتيون": "pymorphy3.shapes.restore_capitalization",
    "باي_مورفي3_شابيس_يس_بونكتواتيون": "pymorphy3.shapes.is_punctuation",
    "باي_مورفي3_شابيس_يس_رومان_رقم": "pymorphy3.shapes.is_roman_number",
    "باي_مورفي3_شابيس_يس_لاتين": "pymorphy3.shapes.is_latin",
    "باي_مورفي3_شابيس_يس_لاتين_حرف": "pymorphy3.shapes.is_latin_char",
    "باي_مورفي3_كلي_بارس": "pymorphy3.cli.parse",
    "باي_مورفي3_كلي_شو_قاموس_ميتا": "pymorphy3.cli.show_dict_meta",
    "باي_مورفي3_كلي_شو_قاموس_ميم_وساج": "pymorphy3.cli.show_dict_mem_usage",
    "باي_مورفي3_وبينكوربورا_قاموس_بارس_بارس_وبينكوربورا_كسمل": "pymorphy3.opencorpora_dict.parse.parse_opencorpora_xml",
    "باي_مورفي3_وبينكوربورا_قاموس_بارس_بارسيد_ديكتيوناري": "pymorphy3.opencorpora_dict.parse.ParsedDictionary",
    "باي_مورفي3_وبينكوربورا_قاموس_بارس_جلب_ديكتيوناري_معلومات": "pymorphy3.opencorpora_dict.parse.get_dictionary_info",
    "باي_مورفي3_وبينكوربورا_قاموس_بارس_كسمل_امسح_يليم": "pymorphy3.opencorpora_dict.parse.xml_clear_elem",
    "باي_مورفي3_وبينكوربورا_قاموس_بروبابيليتي_أضف_كونديتيونال_تاج_بروبابيليتي": "pymorphy3.opencorpora_dict.probability.add_conditional_tag_probability",
    "باي_مورفي3_وبينكوربورا_قاموس_بروبابيليتي_بويلد_كبد_داوج": "pymorphy3.opencorpora_dict.probability.build_cpd_dawg",
    "باي_مورفي3_وبينكوربورا_قاموس_بروبابيليتي_يستيمات_كونديتيونال_تاج_بروبابيليتي": "pymorphy3.opencorpora_dict.probability.estimate_conditional_tag_probability",
    "باي_مورفي3_وبينكوربورا_قاموس_بريبروسيس_أسقط_ونسوبورتيد_بارسيس": "pymorphy3.opencorpora_dict.preprocess.drop_unsupported_parses",
    "باي_مورفي3_وبينكوربورا_قاموس_بريبروسيس_سيمبليفي_تاجس": "pymorphy3.opencorpora_dict.preprocess.simplify_tags",
    "باي_مورفي3_وبينكوربورا_قاموس_ستوراج_اكتب_ميتا": "pymorphy3.opencorpora_dict.storage.write_meta",
    "باي_مورفي3_وبينكوربورا_قاموس_ستوراج_حدّث_ميتا": "pymorphy3.opencorpora_dict.storage.update_meta",
    "باي_مورفي3_وبينكوربورا_قاموس_ستوراج_حمّل_قاموس": "pymorphy3.opencorpora_dict.storage.load_dict",
    "باي_مورفي3_وبينكوربورا_قاموس_ستوراج_حمّل_ميتا": "pymorphy3.opencorpora_dict.storage.load_meta",
    "باي_مورفي3_وبينكوربورا_قاموس_ستوراج_ساف_كومبيليد_قاموس": "pymorphy3.opencorpora_dict.storage.save_compiled_dict",
    "باي_مورفي3_وبينكوربورا_قاموس_ستوراج_لوديد_ديكتيوناري": "pymorphy3.opencorpora_dict.storage.LoadedDictionary",
    "باي_مورفي3_وبينكوربورا_قاموس_غلاف_ديكتيوناري": "pymorphy3.opencorpora_dict.wrapper.Dictionary",
    "باي_مورفي3_وبينكوربورا_قاموس_غلاف_ديكتيوناري_بويلد_باراديجم_معلومات": "pymorphy3.opencorpora_dict.wrapper.Dictionary.build_paradigm_info",
    "باي_مورفي3_وبينكوربورا_قاموس_غلاف_ديكتيوناري_بويلد_تاج_معلومات": "pymorphy3.opencorpora_dict.wrapper.Dictionary.build_tag_info",
    "باي_مورفي3_وبينكوربورا_قاموس_غلاف_ديكتيوناري_بويلد_ستيم": "pymorphy3.opencorpora_dict.wrapper.Dictionary.build_stem",
    "باي_مورفي3_وبينكوربورا_قاموس_غلاف_ديكتيوناري_بويلد_نورمال_فورم": "pymorphy3.opencorpora_dict.wrapper.Dictionary.build_normal_form",
    "باي_مورفي3_وبينكوربورا_قاموس_غلاف_ديكتيوناري_تكرار_كنون_كلمات": "pymorphy3.opencorpora_dict.wrapper.Dictionary.iter_known_words",
    "باي_مورفي3_وبينكوربورا_قاموس_غلاف_ديكتيوناري_كلمة_يس_كنون": "pymorphy3.opencorpora_dict.wrapper.Dictionary.word_is_known",
    "باي_مورفي3_وبينكوربورا_قاموس_كومبيل_كومبيل_بارسيد_قاموس": "pymorphy3.opencorpora_dict.compile.compile_parsed_dict",
    "باي_مورفي3_وبينكوربورا_قاموس_كومبيل_كومبيليد_ديكتيوناري": "pymorphy3.opencorpora_dict.compile.CompiledDictionary",
    "باي_مورفي3_وبينكوربورا_قاموس_كومبيل_كونفيرت_إلى_بيمورفي_2": "pymorphy3.opencorpora_dict.compile.convert_to_pymorphy2",
    "باي_مورفي3_وتيلس_الأطول_كومون_سوبسترينج": "pymorphy3.utils.longest_common_substring",
    "باي_مورفي3_وتيلس_توافيق_من_كل_لينجثس": "pymorphy3.utils.combinations_of_all_lengths",
    "باي_مورفي3_وتيلس_جسون_اقرأ": "pymorphy3.utils.json_read",
    "باي_مورفي3_وتيلس_جسون_اكتب": "pymorphy3.utils.json_write",
    "باي_مورفي3_وتيلس_جلب_ميم_وساج": "pymorphy3.utils.get_mem_usage",
    "باي_مورفي3_وتيلس_كلمة_سبليتس": "pymorphy3.utils.word_splits",
    "باي_مورفي3_وتيلس_كوارجس_ريبر": "pymorphy3.utils.kwargs_repr",
    "باي_مورفي3_وتيلس_لارجيست_يليمينتس": "pymorphy3.utils.largest_elements",
    "باي_مورفي3_وتيلس_ويث_بروجريس": "pymorphy3.utils.with_progress",
    "باي_مورفي3_ونيتس_أساس_أساس_اناليزير_ونيت": "pymorphy3.units.base.BaseAnalyzerUnit",
    "باي_مورفي3_ونيتس_أساس_أساس_اناليزير_ونيت_بارس": "pymorphy3.units.base.BaseAnalyzerUnit.parse",
    "باي_مورفي3_ونيتس_أساس_أساس_اناليزير_ونيت_تاج": "pymorphy3.units.base.BaseAnalyzerUnit.tag",
    "باي_مورفي3_ونيتس_أساس_أساس_اناليزير_ونيت_جلب_ليكسيم": "pymorphy3.units.base.BaseAnalyzerUnit.get_lexeme",
    "باي_مورفي3_ونيتس_أساس_أساس_اناليزير_ونيت_كلون": "pymorphy3.units.base.BaseAnalyzerUnit.clone",
    "باي_مورفي3_ونيتس_أساس_أساس_اناليزير_ونيت_نورماليزيد": "pymorphy3.units.base.BaseAnalyzerUnit.normalized",
    "باي_مورفي3_ونيتس_أساس_أساس_اناليزير_ونيت_ينيت": "pymorphy3.units.base.BaseAnalyzerUnit.init",
    "باي_مورفي3_ونيتس_أساس_انالوجي_اناليزير_ونيت": "pymorphy3.units.base.AnalogyAnalyzerUnit",
    "باي_مورفي3_ونيتس_أساس_انالوجي_اناليزير_ونيت_جلب_ليكسيم": "pymorphy3.units.base.AnalogyAnalyzerUnit.get_lexeme",
    "باي_مورفي3_ونيتس_أساس_انالوجي_اناليزير_ونيت_ليكسيميزير": "pymorphy3.units.base.AnalogyAnalyzerUnit.lexemizer",
    "باي_مورفي3_ونيتس_أساس_انالوجي_اناليزير_ونيت_نورماليزيد": "pymorphy3.units.base.AnalogyAnalyzerUnit.normalized",
    "باي_مورفي3_ونيتس_أساس_انالوجي_اناليزير_ونيت_نورماليزير": "pymorphy3.units.base.AnalogyAnalyzerUnit.normalizer",
    "باي_مورفي3_ونيتس_ابريفياتيونس_ابريفياتيد_أول_اسم_اناليزير": "pymorphy3.units.abbreviations.AbbreviatedFirstNameAnalyzer",
    "باي_مورفي3_ونيتس_ابريفياتيونس_ابريفياتيد_أول_اسم_اناليزير_جلب_ليكسيم": "pymorphy3.units.abbreviations.AbbreviatedFirstNameAnalyzer.get_lexeme",
    "باي_مورفي3_ونيتس_ابريفياتيونس_ابريفياتيد_أول_اسم_اناليزير_نورماليزيد": "pymorphy3.units.abbreviations.AbbreviatedFirstNameAnalyzer.normalized",
    "باي_مورفي3_ونيتس_ابريفياتيونس_ابريفياتيد_أول_اسم_اناليزير_ينيت": "pymorphy3.units.abbreviations.AbbreviatedFirstNameAnalyzer.init",
    "باي_مورفي3_ونيتس_ابريفياتيونس_ابريفياتيد_باترونيميك_اناليزير": "pymorphy3.units.abbreviations.AbbreviatedPatronymicAnalyzer",
    "باي_مورفي3_ونيتس_ابريفياتيونس_ابريفياتيد_باترونيميك_اناليزير_جلب_ليكسيم": "pymorphy3.units.abbreviations.AbbreviatedPatronymicAnalyzer.get_lexeme",
    "باي_مورفي3_ونيتس_ابريفياتيونس_ابريفياتيد_باترونيميك_اناليزير_نورماليزيد": "pymorphy3.units.abbreviations.AbbreviatedPatronymicAnalyzer.normalized",
    "باي_مورفي3_ونيتس_حسب_انالوجي_كنون_بريفيكس_اناليزير": "pymorphy3.units.by_analogy.KnownPrefixAnalyzer",
    "باي_مورفي3_ونيتس_حسب_انالوجي_كنون_بريفيكس_اناليزير_بارس": "pymorphy3.units.by_analogy.KnownPrefixAnalyzer.parse",
    "باي_مورفي3_ونيتس_حسب_انالوجي_كنون_بريفيكس_اناليزير_بوسيبل_سبليتس": "pymorphy3.units.by_analogy.KnownPrefixAnalyzer.possible_splits",
    "باي_مورفي3_ونيتس_حسب_انالوجي_كنون_بريفيكس_اناليزير_تاج": "pymorphy3.units.by_analogy.KnownPrefixAnalyzer.tag",
    "باي_مورفي3_ونيتس_حسب_انالوجي_كنون_بريفيكس_اناليزير_ينيت": "pymorphy3.units.by_analogy.KnownPrefixAnalyzer.init",
    "باي_مورفي3_ونيتس_حسب_انالوجي_كنون_سوفيكس_اناليزير": "pymorphy3.units.by_analogy.KnownSuffixAnalyzer",
    "باي_مورفي3_ونيتس_حسب_انالوجي_كنون_سوفيكس_اناليزير_بارس": "pymorphy3.units.by_analogy.KnownSuffixAnalyzer.parse",
    "باي_مورفي3_ونيتس_حسب_انالوجي_كنون_سوفيكس_اناليزير_تاج": "pymorphy3.units.by_analogy.KnownSuffixAnalyzer.tag",
    "باي_مورفي3_ونيتس_حسب_انالوجي_كنون_سوفيكس_اناليزير_ينيت": "pymorphy3.units.by_analogy.KnownSuffixAnalyzer.init",
    "باي_مورفي3_ونيتس_حسب_انالوجي_ونكنون_بريفيكس_اناليزير": "pymorphy3.units.by_analogy.UnknownPrefixAnalyzer",
    "باي_مورفي3_ونيتس_حسب_انالوجي_ونكنون_بريفيكس_اناليزير_بارس": "pymorphy3.units.by_analogy.UnknownPrefixAnalyzer.parse",
    "باي_مورفي3_ونيتس_حسب_انالوجي_ونكنون_بريفيكس_اناليزير_تاج": "pymorphy3.units.by_analogy.UnknownPrefixAnalyzer.tag",
    "باي_مورفي3_ونيتس_حسب_انالوجي_ونكنون_بريفيكس_اناليزير_ينيت": "pymorphy3.units.by_analogy.UnknownPrefixAnalyzer.init",
    "باي_مورفي3_ونيتس_حسب_شاب_بونكتواتيون_اناليزير": "pymorphy3.units.by_shape.PunctuationAnalyzer",
    "باي_مورفي3_ونيتس_حسب_شاب_بونكتواتيون_اناليزير_تشيك_شاب": "pymorphy3.units.by_shape.PunctuationAnalyzer.check_shape",
    "باي_مورفي3_ونيتس_حسب_شاب_رقم_اناليزير": "pymorphy3.units.by_shape.NumberAnalyzer",
    "باي_مورفي3_ونيتس_حسب_شاب_رقم_اناليزير_تشيك_شاب": "pymorphy3.units.by_shape.NumberAnalyzer.check_shape",
    "باي_مورفي3_ونيتس_حسب_شاب_رقم_اناليزير_جلب_تاج": "pymorphy3.units.by_shape.NumberAnalyzer.get_tag",
    "باي_مورفي3_ونيتس_حسب_شاب_رقم_اناليزير_ينيت": "pymorphy3.units.by_shape.NumberAnalyzer.init",
    "باي_مورفي3_ونيتس_حسب_شاب_رومان_رقم_اناليزير": "pymorphy3.units.by_shape.RomanNumberAnalyzer",
    "باي_مورفي3_ونيتس_حسب_شاب_رومان_رقم_اناليزير_تشيك_شاب": "pymorphy3.units.by_shape.RomanNumberAnalyzer.check_shape",
    "باي_مورفي3_ونيتس_حسب_شاب_لاتين_اناليزير": "pymorphy3.units.by_shape.LatinAnalyzer",
    "باي_مورفي3_ونيتس_حسب_شاب_لاتين_اناليزير_تشيك_شاب": "pymorphy3.units.by_shape.LatinAnalyzer.check_shape",
    "باي_مورفي3_ونيتس_حسب_لوكوب_ديكتيوناري_اناليزير": "pymorphy3.units.by_lookup.DictionaryAnalyzer",
    "باي_مورفي3_ونيتس_حسب_لوكوب_ديكتيوناري_اناليزير_بارس": "pymorphy3.units.by_lookup.DictionaryAnalyzer.parse",
    "باي_مورفي3_ونيتس_حسب_لوكوب_ديكتيوناري_اناليزير_تاج": "pymorphy3.units.by_lookup.DictionaryAnalyzer.tag",
    "باي_مورفي3_ونيتس_حسب_لوكوب_ديكتيوناري_اناليزير_جلب_ليكسيم": "pymorphy3.units.by_lookup.DictionaryAnalyzer.get_lexeme",
    "باي_مورفي3_ونيتس_حسب_لوكوب_ديكتيوناري_اناليزير_نورماليزيد": "pymorphy3.units.by_lookup.DictionaryAnalyzer.normalized",
    "باي_مورفي3_ونيتس_حسب_هيفين_ريبلاك_جراميميس": "pymorphy3.units.by_hyphen.replace_grammemes",
    "باي_مورفي3_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير": "pymorphy3.units.by_hyphen.HyphenAdverbAnalyzer",
    "باي_مورفي3_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير_بارس": "pymorphy3.units.by_hyphen.HyphenAdverbAnalyzer.parse",
    "باي_مورفي3_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير_تاج": "pymorphy3.units.by_hyphen.HyphenAdverbAnalyzer.tag",
    "باي_مورفي3_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير_جلب_ليكسيم": "pymorphy3.units.by_hyphen.HyphenAdverbAnalyzer.get_lexeme",
    "باي_مورفي3_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير_شاولد_بارس": "pymorphy3.units.by_hyphen.HyphenAdverbAnalyzer.should_parse",
    "باي_مورفي3_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير_نورماليزيد": "pymorphy3.units.by_hyphen.HyphenAdverbAnalyzer.normalized",
    "باي_مورفي3_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير_ينيت": "pymorphy3.units.by_hyphen.HyphenAdverbAnalyzer.init",
    "باي_مورفي3_ونيتس_حسب_هيفين_هيفين_سيباراتيد_بارتيكل_اناليزير": "pymorphy3.units.by_hyphen.HyphenSeparatedParticleAnalyzer",
    "باي_مورفي3_ونيتس_حسب_هيفين_هيفين_سيباراتيد_بارتيكل_اناليزير_بارس": "pymorphy3.units.by_hyphen.HyphenSeparatedParticleAnalyzer.parse",
    "باي_مورفي3_ونيتس_حسب_هيفين_هيفين_سيباراتيد_بارتيكل_اناليزير_بوسيبل_سبليتس": "pymorphy3.units.by_hyphen.HyphenSeparatedParticleAnalyzer.possible_splits",
    "باي_مورفي3_ونيتس_حسب_هيفين_هيفين_سيباراتيد_بارتيكل_اناليزير_تاج": "pymorphy3.units.by_hyphen.HyphenSeparatedParticleAnalyzer.tag",
    "باي_مورفي3_ونيتس_حسب_هيفين_هيفين_سيباراتيد_بارتيكل_اناليزير_ليكسيميزير": "pymorphy3.units.by_hyphen.HyphenSeparatedParticleAnalyzer.lexemizer",
    "باي_مورفي3_ونيتس_حسب_هيفين_هيفين_سيباراتيد_بارتيكل_اناليزير_نورماليزير": "pymorphy3.units.by_hyphen.HyphenSeparatedParticleAnalyzer.normalizer",
    "باي_مورفي3_ونيتس_حسب_هيفين_هيفيناتيد_كلمات_اناليزير": "pymorphy3.units.by_hyphen.HyphenatedWordsAnalyzer",
    "باي_مورفي3_ونيتس_حسب_هيفين_هيفيناتيد_كلمات_اناليزير_بارس": "pymorphy3.units.by_hyphen.HyphenatedWordsAnalyzer.parse",
    "باي_مورفي3_ونيتس_حسب_هيفين_هيفيناتيد_كلمات_اناليزير_جلب_ليكسيم": "pymorphy3.units.by_hyphen.HyphenatedWordsAnalyzer.get_lexeme",
    "باي_مورفي3_ونيتس_حسب_هيفين_هيفيناتيد_كلمات_اناليزير_نورماليزيد": "pymorphy3.units.by_hyphen.HyphenatedWordsAnalyzer.normalized",
    "باي_مورفي3_ونيتس_حسب_هيفين_هيفيناتيد_كلمات_اناليزير_ينيت": "pymorphy3.units.by_hyphen.HyphenatedWordsAnalyzer.init",
    "باي_مورفي3_ونيتس_وتيلس_أضف_بارس_يف_نوت_سين": "pymorphy3.units.utils.add_parse_if_not_seen",
    "باي_مورفي3_ونيتس_وتيلس_أضف_تاج_يف_نوت_سين": "pymorphy3.units.utils.add_tag_if_not_seen",
    "باي_مورفي3_ونيتس_وتيلس_ألحق_ميثود": "pymorphy3.units.utils.append_method",
    "باي_مورفي3_ونيتس_وتيلس_ريبلاك_ميثودس_ستاك": "pymorphy3.units.utils.replace_methods_stack",
    "باي_مورفي3_ونيتس_وتيلس_ويث_بريفيكس": "pymorphy3.units.utils.with_prefix",
    "باي_مورفي3_ونيتس_وتيلس_ويث_سوفيكس": "pymorphy3.units.utils.with_suffix",
    "باي_مورفي3_ونيتس_وتيلس_ويثاوت_آخر_ميثود": "pymorphy3.units.utils.without_last_method",
    "باي_مورفي3_ونيتس_وتيلس_ويثاوت_ثابت_بريفيكس": "pymorphy3.units.utils.without_fixed_prefix",
    "باي_مورفي3_ونيتس_وتيلس_ويثاوت_ثابت_سوفيكس": "pymorphy3.units.utils.without_fixed_suffix",
    "باي_مورفي3_ونيتس_ونكن_ونكن_اناليزير": "pymorphy3.units.unkn.UnknAnalyzer",
    "باي_مورفي3_ونيتس_ونكن_ونكن_اناليزير_بارس": "pymorphy3.units.unkn.UnknAnalyzer.parse",
    "باي_مورفي3_ونيتس_ونكن_ونكن_اناليزير_تاج": "pymorphy3.units.unkn.UnknAnalyzer.tag",
    "باي_مورفي3_ونيتس_ونكن_ونكن_اناليزير_جلب_ليكسيم": "pymorphy3.units.unkn.UnknAnalyzer.get_lexeme",
    "باي_مورفي3_ونيتس_ونكن_ونكن_اناليزير_نورماليزيد": "pymorphy3.units.unkn.UnknAnalyzer.normalized",
    "باي_مورفي3_ونيتس_ونكن_ونكن_اناليزير_ينيت": "pymorphy3.units.unkn.UnknAnalyzer.init",
}

PYMORPHY3_CONSTS = {
    "باي_مورفي3_اناليزير_مورف_اناليزير_DICT_PATH_ENV_فاريابل": "pymorphy3.analyzer.MorphAnalyzer.DICT_PATH_ENV_VARIABLE",
    "باي_مورفي3_تاجسيت_سيريليك_وبينكوربورا_تاج_فورمات": "pymorphy3.tagset.CyrillicOpencorporaTag.FORMAT",
    "باي_مورفي3_تاجسيت_وبينكوربورا_تاج_فورمات": "pymorphy3.tagset.OpencorporaTag.FORMAT",
    "باي_مورفي3_داوج_بريديكتيون_سوفيكسيس_DAWG_DATA_فورمات": "pymorphy3.dawg.PredictionSuffixesDAWG.DATA_FORMAT",
    "باي_مورفي3_داوج_كلمات_داوج_DATA_فورمات": "pymorphy3.dawg.WordsDawg.DATA_FORMAT",
    "باي_مورفي3_داوج_كونديتيونال_بروب_ديست_DAWG_مولتيبلير": "pymorphy3.dawg.ConditionalProbDistDAWG.MULTIPLIER",
    "باي_مورفي3_داوج_يكستينسيون_افيلابل": "pymorphy3.dawg.EXTENSION_AVAILABLE",
    "باي_مورفي3_لانج_رو_إعداد_ينيتيال_ليتيرس": "pymorphy3.lang.ru.config.INITIAL_LETTERS",
    "باي_مورفي3_لانج_رو_ينيتيال_ليتيرس": "pymorphy3.lang.ru.INITIAL_LETTERS",
    "باي_مورفي3_لانج_وك_إعداد_ينيتيال_ليتيرس": "pymorphy3.lang.uk.config.INITIAL_LETTERS",
    "باي_مورفي3_لانج_وك_ينيتيال_ليتيرس": "pymorphy3.lang.uk.INITIAL_LETTERS",
    "باي_مورفي3_وبينكوربورا_قاموس_ستوراج_كورينت_فورمات_فيرسيون": "pymorphy3.opencorpora_dict.storage.CURRENT_FORMAT_VERSION",
    "باي_مورفي3_وبينكوربورا_قاموس_غلاف_TYPE_تشيكينج": "pymorphy3.opencorpora_dict.wrapper.TYPE_CHECKING",
    "باي_مورفي3_ونيتس_أساس_TYPE_تشيكينج": "pymorphy3.units.base.TYPE_CHECKING",
    "باي_مورفي3_ونيتس_ابريفياتيونس_ابريفياتيد_أول_اسم_اناليزير_TAG_باتيرن": "pymorphy3.units.abbreviations.AbbreviatedFirstNameAnalyzer.TAG_PATTERN",
    "باي_مورفي3_ونيتس_ابريفياتيونس_ابريفياتيد_باترونيميك_اناليزير_TAG_باتيرن": "pymorphy3.units.abbreviations.AbbreviatedPatronymicAnalyzer.TAG_PATTERN",
    "باي_مورفي3_ونيتس_حسب_شاب_بونكتواتيون_اناليزير_TAG_STR": "pymorphy3.units.by_shape.PunctuationAnalyzer.TAG_STR",
    "باي_مورفي3_ونيتس_حسب_شاب_بونكتواتيون_اناليزير_TAG_STR_CYR": "pymorphy3.units.by_shape.PunctuationAnalyzer.TAG_STR_CYR",
    "باي_مورفي3_ونيتس_حسب_شاب_رومان_رقم_اناليزير_TAG_STR": "pymorphy3.units.by_shape.RomanNumberAnalyzer.TAG_STR",
    "باي_مورفي3_ونيتس_حسب_شاب_رومان_رقم_اناليزير_TAG_STR_CYR": "pymorphy3.units.by_shape.RomanNumberAnalyzer.TAG_STR_CYR",
    "باي_مورفي3_ونيتس_حسب_شاب_لاتين_اناليزير_TAG_STR": "pymorphy3.units.by_shape.LatinAnalyzer.TAG_STR",
    "باي_مورفي3_ونيتس_حسب_شاب_لاتين_اناليزير_TAG_STR_CYR": "pymorphy3.units.by_shape.LatinAnalyzer.TAG_STR_CYR",
    "باي_مورفي3_ونيتس_حسب_هيفين_TYPE_تشيكينج": "pymorphy3.units.by_hyphen.TYPE_CHECKING",
}

IMPORT_MODULES = ['pymorphy3', 'pymorphy3.analyzer', 'pymorphy3.cli', 'pymorphy3.dawg', 'pymorphy3.lang.ru', 'pymorphy3.lang.ru.config', 'pymorphy3.lang.uk', 'pymorphy3.lang.uk.config', 'pymorphy3.opencorpora_dict.compile', 'pymorphy3.opencorpora_dict.parse', 'pymorphy3.opencorpora_dict.preprocess', 'pymorphy3.opencorpora_dict.probability', 'pymorphy3.opencorpora_dict.storage', 'pymorphy3.opencorpora_dict.wrapper', 'pymorphy3.shapes', 'pymorphy3.tagset', 'pymorphy3.tokenizers', 'pymorphy3.units.abbreviations', 'pymorphy3.units.base', 'pymorphy3.units.by_analogy', 'pymorphy3.units.by_hyphen', 'pymorphy3.units.by_lookup', 'pymorphy3.units.by_shape', 'pymorphy3.units.unkn', 'pymorphy3.units.utils', 'pymorphy3.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pymorphy3)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYMORPHY3_HELP = [
    "# pymorphy3 - التحليل الصرفي",
]

_PYMORPHY3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pymorphy3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYMORPHY3_CONSTS:
        return PYMORPHY3_CONSTS[word]
    if word in PYMORPHY3_FUNCS:
        return PYMORPHY3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYMORPHY3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYMORPHY3_TOKEN.sub(_pymorphy3_replace, text)
