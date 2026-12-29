Last updated: 2026-12-02

# مكتبة pymorphy3 للغة APL

التحليل الصرفي. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pymorphy3`.

## التثبيت

```
عمار مكتبة تحميل pymorphy3
```

أو من داخل مشروعك:

```apl
استورد pymorphy3
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pymorphy3`، فلازم تكون متسطبة:

```
pip install pymorphy3
```

## الكلمات اللي بتضيفها

**185 عنصراً عربياً** (الدوال: 162، الثوابت: 23).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باي_مورفي3_اناليزير_بارس` | `pymorphy3.analyzer.Parse` | دالة |
| `باي_مورفي3_اناليزير_بارس_ماك_اجري_ويث_رقم` | `pymorphy3.analyzer.Parse.make_agree_with_number` | دالة |
| `باي_مورفي3_اناليزير_بارس_ينفليكت` | `pymorphy3.analyzer.Parse.inflect` | دالة |
| `باي_مورفي3_اناليزير_بروبابيليتي_يستيماتور` | `pymorphy3.analyzer.ProbabilityEstimator` | دالة |
| `باي_مورفي3_اناليزير_بروبابيليتي_يستيماتور_ابلي_إلى_بارسيس` | `pymorphy3.analyzer.ProbabilityEstimator.apply_to_parses` | دالة |
| `باي_مورفي3_اناليزير_بروبابيليتي_يستيماتور_ابلي_إلى_تاجس` | `pymorphy3.analyzer.ProbabilityEstimator.apply_to_tags` | دالة |
| `باي_مورفي3_اناليزير_لانج_قاموس_مسار` | `pymorphy3.analyzer.lang_dict_path` | دالة |
| `باي_مورفي3_اناليزير_مورف_اناليزير` | `pymorphy3.analyzer.MorphAnalyzer` | دالة |
| `باي_مورفي3_اناليزير_مورف_اناليزير_بارس` | `pymorphy3.analyzer.MorphAnalyzer.parse` | دالة |
| `باي_مورفي3_اناليزير_مورف_اناليزير_تاج` | `pymorphy3.analyzer.MorphAnalyzer.tag` | دالة |
| `باي_مورفي3_اناليزير_مورف_اناليزير_تشوس_ديكتيوناري_مسار` | `pymorphy3.analyzer.MorphAnalyzer.choose_dictionary_path` | دالة |
| `باي_مورفي3_اناليزير_مورف_اناليزير_تشوس_لانجواج` | `pymorphy3.analyzer.MorphAnalyzer.choose_language` | دالة |
| `باي_مورفي3_اناليزير_مورف_اناليزير_تكرار_كنون_كلمة_بارسيس` | `pymorphy3.analyzer.MorphAnalyzer.iter_known_word_parses` | دالة |
| `باي_مورفي3_اناليزير_مورف_اناليزير_جلب_ليكسيم` | `pymorphy3.analyzer.MorphAnalyzer.get_lexeme` | دالة |
| `باي_مورفي3_اناليزير_مورف_اناليزير_سير_2_لات` | `pymorphy3.analyzer.MorphAnalyzer.cyr2lat` | دالة |
| `باي_مورفي3_اناليزير_مورف_اناليزير_كلمة_يس_كنون` | `pymorphy3.analyzer.MorphAnalyzer.word_is_known` | دالة |
| `باي_مورفي3_اناليزير_مورف_اناليزير_لات_2_سير` | `pymorphy3.analyzer.MorphAnalyzer.lat2cyr` | دالة |
| `باي_مورفي3_اناليزير_مورف_اناليزير_نورمال_فورمس` | `pymorphy3.analyzer.MorphAnalyzer.normal_forms` | دالة |
| `باي_مورفي3_تاجسيت_سيريليك_وبينكوربورا_تاج` | `pymorphy3.tagset.CyrillicOpencorporaTag` | دالة |
| `باي_مورفي3_تاجسيت_وبينكوربورا_تاج` | `pymorphy3.tagset.OpencorporaTag` | دالة |
| `باي_مورفي3_تاجسيت_وبينكوربورا_تاج_أضف_جراميميس_إلى_كنون` | `pymorphy3.tagset.OpencorporaTag.add_grammemes_to_known` | دالة |
| `باي_مورفي3_تاجسيت_وبينكوربورا_تاج_جراميم_يس_كنون` | `pymorphy3.tagset.OpencorporaTag.grammeme_is_known` | دالة |
| `باي_مورفي3_تاجسيت_وبينكوربورا_تاج_سير_2_لات` | `pymorphy3.tagset.OpencorporaTag.cyr2lat` | دالة |
| `باي_مورفي3_تاجسيت_وبينكوربورا_تاج_فيكس_رار_كاسيس` | `pymorphy3.tagset.OpencorporaTag.fix_rare_cases` | دالة |
| `باي_مورفي3_تاجسيت_وبينكوربورا_تاج_لات_2_سير` | `pymorphy3.tagset.OpencorporaTag.lat2cyr` | دالة |
| `باي_مورفي3_تاجسيت_وبينكوربورا_تاج_نوميرال_اجريمينت_جراميميس` | `pymorphy3.tagset.OpencorporaTag.numeral_agreement_grammemes` | دالة |
| `باي_مورفي3_تاجسيت_وبينكوربورا_تاج_وبداتيد_جراميميس` | `pymorphy3.tagset.OpencorporaTag.updated_grammemes` | دالة |
| `باي_مورفي3_تاجسيت_وبينكوربورا_تاج_يس_برودوكتيف` | `pymorphy3.tagset.OpencorporaTag.is_productive` | دالة |
| `باي_مورفي3_توكينيزيرس_سيمبل_كلمة_توكينيز` | `pymorphy3.tokenizers.simple_word_tokenize` | دالة |
| `باي_مورفي3_داوج_اسيرت_كان_إنشاء` | `pymorphy3.dawg.assert_can_create` | دالة |
| `باي_مورفي3_داوج_بريديكتيون_سوفيكسيس_DAWG` | `pymorphy3.dawg.PredictionSuffixesDAWG` | دالة |
| `باي_مورفي3_داوج_بيثون_بريفيكس_ماتشير` | `pymorphy3.dawg.PythonPrefixMatcher` | دالة |
| `باي_مورفي3_داوج_بيثون_بريفيكس_ماتشير_بريفيكسيس` | `pymorphy3.dawg.PythonPrefixMatcher.prefixes` | دالة |
| `باي_مورفي3_داوج_بيثون_بريفيكس_ماتشير_يس_بريفيكسيد` | `pymorphy3.dawg.PythonPrefixMatcher.is_prefixed` | دالة |
| `باي_مورفي3_داوج_داوج_بريفيكس_ماتشير` | `pymorphy3.dawg.DawgPrefixMatcher` | دالة |
| `باي_مورفي3_داوج_داوج_بريفيكس_ماتشير_يس_بريفيكسيد` | `pymorphy3.dawg.DawgPrefixMatcher.is_prefixed` | دالة |
| `باي_مورفي3_داوج_كلمات_داوج` | `pymorphy3.dawg.WordsDawg` | دالة |
| `باي_مورفي3_داوج_كونديتيونال_بروب_ديست_DAWG` | `pymorphy3.dawg.ConditionalProbDistDAWG` | دالة |
| `باي_مورفي3_داوج_كونديتيونال_بروب_ديست_DAWG_بروب` | `pymorphy3.dawg.ConditionalProbDistDAWG.prob` | دالة |
| `باي_مورفي3_شابيس_ريستور_كابيتاليزاتيون` | `pymorphy3.shapes.restore_capitalization` | دالة |
| `باي_مورفي3_شابيس_يس_بونكتواتيون` | `pymorphy3.shapes.is_punctuation` | دالة |
| `باي_مورفي3_شابيس_يس_رومان_رقم` | `pymorphy3.shapes.is_roman_number` | دالة |
| `باي_مورفي3_شابيس_يس_لاتين` | `pymorphy3.shapes.is_latin` | دالة |
| `باي_مورفي3_شابيس_يس_لاتين_حرف` | `pymorphy3.shapes.is_latin_char` | دالة |
| `باي_مورفي3_كلي_بارس` | `pymorphy3.cli.parse` | دالة |
| `باي_مورفي3_كلي_شو_قاموس_ميتا` | `pymorphy3.cli.show_dict_meta` | دالة |
| `باي_مورفي3_كلي_شو_قاموس_ميم_وساج` | `pymorphy3.cli.show_dict_mem_usage` | دالة |
| `باي_مورفي3_وبينكوربورا_قاموس_بارس_بارس_وبينكوربورا_كسمل` | `pymorphy3.opencorpora_dict.parse.parse_opencorpora_xml` | دالة |
| `باي_مورفي3_وبينكوربورا_قاموس_بارس_بارسيد_ديكتيوناري` | `pymorphy3.opencorpora_dict.parse.ParsedDictionary` | دالة |
| `باي_مورفي3_وبينكوربورا_قاموس_بارس_جلب_ديكتيوناري_معلومات` | `pymorphy3.opencorpora_dict.parse.get_dictionary_info` | دالة |
| `باي_مورفي3_وبينكوربورا_قاموس_بارس_كسمل_امسح_يليم` | `pymorphy3.opencorpora_dict.parse.xml_clear_elem` | دالة |
| `باي_مورفي3_وبينكوربورا_قاموس_بروبابيليتي_أضف_كونديتيونال_تاج_بروبابيليتي` | `pymorphy3.opencorpora_dict.probability.add_conditional_tag_probability` | دالة |
| `باي_مورفي3_وبينكوربورا_قاموس_بروبابيليتي_بويلد_كبد_داوج` | `pymorphy3.opencorpora_dict.probability.build_cpd_dawg` | دالة |
| `باي_مورفي3_وبينكوربورا_قاموس_بروبابيليتي_يستيمات_كونديتيونال_تاج_بروبابيليتي` | `pymorphy3.opencorpora_dict.probability.estimate_conditional_tag_probability` | دالة |
| `باي_مورفي3_وبينكوربورا_قاموس_بريبروسيس_أسقط_ونسوبورتيد_بارسيس` | `pymorphy3.opencorpora_dict.preprocess.drop_unsupported_parses` | دالة |
| `باي_مورفي3_وبينكوربورا_قاموس_بريبروسيس_سيمبليفي_تاجس` | `pymorphy3.opencorpora_dict.preprocess.simplify_tags` | دالة |
| `باي_مورفي3_وبينكوربورا_قاموس_ستوراج_اكتب_ميتا` | `pymorphy3.opencorpora_dict.storage.write_meta` | دالة |
| `باي_مورفي3_وبينكوربورا_قاموس_ستوراج_حدّث_ميتا` | `pymorphy3.opencorpora_dict.storage.update_meta` | دالة |
| `باي_مورفي3_وبينكوربورا_قاموس_ستوراج_حمّل_قاموس` | `pymorphy3.opencorpora_dict.storage.load_dict` | دالة |
| `باي_مورفي3_وبينكوربورا_قاموس_ستوراج_حمّل_ميتا` | `pymorphy3.opencorpora_dict.storage.load_meta` | دالة |
| `باي_مورفي3_وبينكوربورا_قاموس_ستوراج_ساف_كومبيليد_قاموس` | `pymorphy3.opencorpora_dict.storage.save_compiled_dict` | دالة |
| `باي_مورفي3_وبينكوربورا_قاموس_ستوراج_لوديد_ديكتيوناري` | `pymorphy3.opencorpora_dict.storage.LoadedDictionary` | دالة |
| `باي_مورفي3_وبينكوربورا_قاموس_غلاف_ديكتيوناري` | `pymorphy3.opencorpora_dict.wrapper.Dictionary` | دالة |
| `باي_مورفي3_وبينكوربورا_قاموس_غلاف_ديكتيوناري_بويلد_باراديجم_معلومات` | `pymorphy3.opencorpora_dict.wrapper.Dictionary.build_paradigm_info` | دالة |
| `باي_مورفي3_وبينكوربورا_قاموس_غلاف_ديكتيوناري_بويلد_تاج_معلومات` | `pymorphy3.opencorpora_dict.wrapper.Dictionary.build_tag_info` | دالة |
| `باي_مورفي3_وبينكوربورا_قاموس_غلاف_ديكتيوناري_بويلد_ستيم` | `pymorphy3.opencorpora_dict.wrapper.Dictionary.build_stem` | دالة |
| `باي_مورفي3_وبينكوربورا_قاموس_غلاف_ديكتيوناري_بويلد_نورمال_فورم` | `pymorphy3.opencorpora_dict.wrapper.Dictionary.build_normal_form` | دالة |
| `باي_مورفي3_وبينكوربورا_قاموس_غلاف_ديكتيوناري_تكرار_كنون_كلمات` | `pymorphy3.opencorpora_dict.wrapper.Dictionary.iter_known_words` | دالة |
| `باي_مورفي3_وبينكوربورا_قاموس_غلاف_ديكتيوناري_كلمة_يس_كنون` | `pymorphy3.opencorpora_dict.wrapper.Dictionary.word_is_known` | دالة |
| `باي_مورفي3_وبينكوربورا_قاموس_كومبيل_كومبيل_بارسيد_قاموس` | `pymorphy3.opencorpora_dict.compile.compile_parsed_dict` | دالة |
| `باي_مورفي3_وبينكوربورا_قاموس_كومبيل_كومبيليد_ديكتيوناري` | `pymorphy3.opencorpora_dict.compile.CompiledDictionary` | دالة |
| `باي_مورفي3_وبينكوربورا_قاموس_كومبيل_كونفيرت_إلى_بيمورفي_2` | `pymorphy3.opencorpora_dict.compile.convert_to_pymorphy2` | دالة |
| `باي_مورفي3_وتيلس_الأطول_كومون_سوبسترينج` | `pymorphy3.utils.longest_common_substring` | دالة |
| `باي_مورفي3_وتيلس_توافيق_من_كل_لينجثس` | `pymorphy3.utils.combinations_of_all_lengths` | دالة |
| `باي_مورفي3_وتيلس_جسون_اقرأ` | `pymorphy3.utils.json_read` | دالة |
| `باي_مورفي3_وتيلس_جسون_اكتب` | `pymorphy3.utils.json_write` | دالة |
| `باي_مورفي3_وتيلس_جلب_ميم_وساج` | `pymorphy3.utils.get_mem_usage` | دالة |
| `باي_مورفي3_وتيلس_كلمة_سبليتس` | `pymorphy3.utils.word_splits` | دالة |
| `باي_مورفي3_وتيلس_كوارجس_ريبر` | `pymorphy3.utils.kwargs_repr` | دالة |
| `باي_مورفي3_وتيلس_لارجيست_يليمينتس` | `pymorphy3.utils.largest_elements` | دالة |
| `باي_مورفي3_وتيلس_ويث_بروجريس` | `pymorphy3.utils.with_progress` | دالة |
| `باي_مورفي3_ونيتس_أساس_أساس_اناليزير_ونيت` | `pymorphy3.units.base.BaseAnalyzerUnit` | دالة |
| `باي_مورفي3_ونيتس_أساس_أساس_اناليزير_ونيت_بارس` | `pymorphy3.units.base.BaseAnalyzerUnit.parse` | دالة |
| `باي_مورفي3_ونيتس_أساس_أساس_اناليزير_ونيت_تاج` | `pymorphy3.units.base.BaseAnalyzerUnit.tag` | دالة |
| `باي_مورفي3_ونيتس_أساس_أساس_اناليزير_ونيت_جلب_ليكسيم` | `pymorphy3.units.base.BaseAnalyzerUnit.get_lexeme` | دالة |
| `باي_مورفي3_ونيتس_أساس_أساس_اناليزير_ونيت_كلون` | `pymorphy3.units.base.BaseAnalyzerUnit.clone` | دالة |
| `باي_مورفي3_ونيتس_أساس_أساس_اناليزير_ونيت_نورماليزيد` | `pymorphy3.units.base.BaseAnalyzerUnit.normalized` | دالة |
| `باي_مورفي3_ونيتس_أساس_أساس_اناليزير_ونيت_ينيت` | `pymorphy3.units.base.BaseAnalyzerUnit.init` | دالة |
| `باي_مورفي3_ونيتس_أساس_انالوجي_اناليزير_ونيت` | `pymorphy3.units.base.AnalogyAnalyzerUnit` | دالة |
| `باي_مورفي3_ونيتس_أساس_انالوجي_اناليزير_ونيت_جلب_ليكسيم` | `pymorphy3.units.base.AnalogyAnalyzerUnit.get_lexeme` | دالة |
| `باي_مورفي3_ونيتس_أساس_انالوجي_اناليزير_ونيت_ليكسيميزير` | `pymorphy3.units.base.AnalogyAnalyzerUnit.lexemizer` | دالة |
| `باي_مورفي3_ونيتس_أساس_انالوجي_اناليزير_ونيت_نورماليزيد` | `pymorphy3.units.base.AnalogyAnalyzerUnit.normalized` | دالة |
| `باي_مورفي3_ونيتس_أساس_انالوجي_اناليزير_ونيت_نورماليزير` | `pymorphy3.units.base.AnalogyAnalyzerUnit.normalizer` | دالة |
| `باي_مورفي3_ونيتس_ابريفياتيونس_ابريفياتيد_أول_اسم_اناليزير` | `pymorphy3.units.abbreviations.AbbreviatedFirstNameAnalyzer` | دالة |
| `باي_مورفي3_ونيتس_ابريفياتيونس_ابريفياتيد_أول_اسم_اناليزير_جلب_ليكسيم` | `pymorphy3.units.abbreviations.AbbreviatedFirstNameAnalyzer.get_lexeme` | دالة |
| `باي_مورفي3_ونيتس_ابريفياتيونس_ابريفياتيد_أول_اسم_اناليزير_نورماليزيد` | `pymorphy3.units.abbreviations.AbbreviatedFirstNameAnalyzer.normalized` | دالة |
| `باي_مورفي3_ونيتس_ابريفياتيونس_ابريفياتيد_أول_اسم_اناليزير_ينيت` | `pymorphy3.units.abbreviations.AbbreviatedFirstNameAnalyzer.init` | دالة |
| `باي_مورفي3_ونيتس_ابريفياتيونس_ابريفياتيد_باترونيميك_اناليزير` | `pymorphy3.units.abbreviations.AbbreviatedPatronymicAnalyzer` | دالة |
| `باي_مورفي3_ونيتس_ابريفياتيونس_ابريفياتيد_باترونيميك_اناليزير_جلب_ليكسيم` | `pymorphy3.units.abbreviations.AbbreviatedPatronymicAnalyzer.get_lexeme` | دالة |
| `باي_مورفي3_ونيتس_ابريفياتيونس_ابريفياتيد_باترونيميك_اناليزير_نورماليزيد` | `pymorphy3.units.abbreviations.AbbreviatedPatronymicAnalyzer.normalized` | دالة |
| `باي_مورفي3_ونيتس_حسب_انالوجي_كنون_بريفيكس_اناليزير` | `pymorphy3.units.by_analogy.KnownPrefixAnalyzer` | دالة |
| `باي_مورفي3_ونيتس_حسب_انالوجي_كنون_بريفيكس_اناليزير_بارس` | `pymorphy3.units.by_analogy.KnownPrefixAnalyzer.parse` | دالة |
| `باي_مورفي3_ونيتس_حسب_انالوجي_كنون_بريفيكس_اناليزير_بوسيبل_سبليتس` | `pymorphy3.units.by_analogy.KnownPrefixAnalyzer.possible_splits` | دالة |
| `باي_مورفي3_ونيتس_حسب_انالوجي_كنون_بريفيكس_اناليزير_تاج` | `pymorphy3.units.by_analogy.KnownPrefixAnalyzer.tag` | دالة |
| `باي_مورفي3_ونيتس_حسب_انالوجي_كنون_بريفيكس_اناليزير_ينيت` | `pymorphy3.units.by_analogy.KnownPrefixAnalyzer.init` | دالة |
| `باي_مورفي3_ونيتس_حسب_انالوجي_كنون_سوفيكس_اناليزير` | `pymorphy3.units.by_analogy.KnownSuffixAnalyzer` | دالة |
| `باي_مورفي3_ونيتس_حسب_انالوجي_كنون_سوفيكس_اناليزير_بارس` | `pymorphy3.units.by_analogy.KnownSuffixAnalyzer.parse` | دالة |
| `باي_مورفي3_ونيتس_حسب_انالوجي_كنون_سوفيكس_اناليزير_تاج` | `pymorphy3.units.by_analogy.KnownSuffixAnalyzer.tag` | دالة |
| `باي_مورفي3_ونيتس_حسب_انالوجي_كنون_سوفيكس_اناليزير_ينيت` | `pymorphy3.units.by_analogy.KnownSuffixAnalyzer.init` | دالة |
| `باي_مورفي3_ونيتس_حسب_انالوجي_ونكنون_بريفيكس_اناليزير` | `pymorphy3.units.by_analogy.UnknownPrefixAnalyzer` | دالة |
| `باي_مورفي3_ونيتس_حسب_انالوجي_ونكنون_بريفيكس_اناليزير_بارس` | `pymorphy3.units.by_analogy.UnknownPrefixAnalyzer.parse` | دالة |
| `باي_مورفي3_ونيتس_حسب_انالوجي_ونكنون_بريفيكس_اناليزير_تاج` | `pymorphy3.units.by_analogy.UnknownPrefixAnalyzer.tag` | دالة |
| `باي_مورفي3_ونيتس_حسب_انالوجي_ونكنون_بريفيكس_اناليزير_ينيت` | `pymorphy3.units.by_analogy.UnknownPrefixAnalyzer.init` | دالة |
| `باي_مورفي3_ونيتس_حسب_شاب_بونكتواتيون_اناليزير` | `pymorphy3.units.by_shape.PunctuationAnalyzer` | دالة |
| `باي_مورفي3_ونيتس_حسب_شاب_بونكتواتيون_اناليزير_تشيك_شاب` | `pymorphy3.units.by_shape.PunctuationAnalyzer.check_shape` | دالة |
| `باي_مورفي3_ونيتس_حسب_شاب_رقم_اناليزير` | `pymorphy3.units.by_shape.NumberAnalyzer` | دالة |
| `باي_مورفي3_ونيتس_حسب_شاب_رقم_اناليزير_تشيك_شاب` | `pymorphy3.units.by_shape.NumberAnalyzer.check_shape` | دالة |
| `باي_مورفي3_ونيتس_حسب_شاب_رقم_اناليزير_جلب_تاج` | `pymorphy3.units.by_shape.NumberAnalyzer.get_tag` | دالة |
| `باي_مورفي3_ونيتس_حسب_شاب_رقم_اناليزير_ينيت` | `pymorphy3.units.by_shape.NumberAnalyzer.init` | دالة |
| `باي_مورفي3_ونيتس_حسب_شاب_رومان_رقم_اناليزير` | `pymorphy3.units.by_shape.RomanNumberAnalyzer` | دالة |
| `باي_مورفي3_ونيتس_حسب_شاب_رومان_رقم_اناليزير_تشيك_شاب` | `pymorphy3.units.by_shape.RomanNumberAnalyzer.check_shape` | دالة |
| `باي_مورفي3_ونيتس_حسب_شاب_لاتين_اناليزير` | `pymorphy3.units.by_shape.LatinAnalyzer` | دالة |
| `باي_مورفي3_ونيتس_حسب_شاب_لاتين_اناليزير_تشيك_شاب` | `pymorphy3.units.by_shape.LatinAnalyzer.check_shape` | دالة |
| `باي_مورفي3_ونيتس_حسب_لوكوب_ديكتيوناري_اناليزير` | `pymorphy3.units.by_lookup.DictionaryAnalyzer` | دالة |
| `باي_مورفي3_ونيتس_حسب_لوكوب_ديكتيوناري_اناليزير_بارس` | `pymorphy3.units.by_lookup.DictionaryAnalyzer.parse` | دالة |
| `باي_مورفي3_ونيتس_حسب_لوكوب_ديكتيوناري_اناليزير_تاج` | `pymorphy3.units.by_lookup.DictionaryAnalyzer.tag` | دالة |
| `باي_مورفي3_ونيتس_حسب_لوكوب_ديكتيوناري_اناليزير_جلب_ليكسيم` | `pymorphy3.units.by_lookup.DictionaryAnalyzer.get_lexeme` | دالة |
| `باي_مورفي3_ونيتس_حسب_لوكوب_ديكتيوناري_اناليزير_نورماليزيد` | `pymorphy3.units.by_lookup.DictionaryAnalyzer.normalized` | دالة |
| `باي_مورفي3_ونيتس_حسب_هيفين_ريبلاك_جراميميس` | `pymorphy3.units.by_hyphen.replace_grammemes` | دالة |
| `باي_مورفي3_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير` | `pymorphy3.units.by_hyphen.HyphenAdverbAnalyzer` | دالة |
| `باي_مورفي3_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير_بارس` | `pymorphy3.units.by_hyphen.HyphenAdverbAnalyzer.parse` | دالة |
| `باي_مورفي3_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير_تاج` | `pymorphy3.units.by_hyphen.HyphenAdverbAnalyzer.tag` | دالة |
| `باي_مورفي3_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير_جلب_ليكسيم` | `pymorphy3.units.by_hyphen.HyphenAdverbAnalyzer.get_lexeme` | دالة |
| `باي_مورفي3_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير_شاولد_بارس` | `pymorphy3.units.by_hyphen.HyphenAdverbAnalyzer.should_parse` | دالة |
| `باي_مورفي3_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير_نورماليزيد` | `pymorphy3.units.by_hyphen.HyphenAdverbAnalyzer.normalized` | دالة |
| `باي_مورفي3_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير_ينيت` | `pymorphy3.units.by_hyphen.HyphenAdverbAnalyzer.init` | دالة |
| `باي_مورفي3_ونيتس_حسب_هيفين_هيفين_سيباراتيد_بارتيكل_اناليزير` | `pymorphy3.units.by_hyphen.HyphenSeparatedParticleAnalyzer` | دالة |
| `باي_مورفي3_ونيتس_حسب_هيفين_هيفين_سيباراتيد_بارتيكل_اناليزير_بارس` | `pymorphy3.units.by_hyphen.HyphenSeparatedParticleAnalyzer.parse` | دالة |
| `باي_مورفي3_ونيتس_حسب_هيفين_هيفين_سيباراتيد_بارتيكل_اناليزير_بوسيبل_سبليتس` | `pymorphy3.units.by_hyphen.HyphenSeparatedParticleAnalyzer.possible_splits` | دالة |
| `باي_مورفي3_ونيتس_حسب_هيفين_هيفين_سيباراتيد_بارتيكل_اناليزير_تاج` | `pymorphy3.units.by_hyphen.HyphenSeparatedParticleAnalyzer.tag` | دالة |
| `باي_مورفي3_ونيتس_حسب_هيفين_هيفين_سيباراتيد_بارتيكل_اناليزير_ليكسيميزير` | `pymorphy3.units.by_hyphen.HyphenSeparatedParticleAnalyzer.lexemizer` | دالة |
| `باي_مورفي3_ونيتس_حسب_هيفين_هيفين_سيباراتيد_بارتيكل_اناليزير_نورماليزير` | `pymorphy3.units.by_hyphen.HyphenSeparatedParticleAnalyzer.normalizer` | دالة |
| `باي_مورفي3_ونيتس_حسب_هيفين_هيفيناتيد_كلمات_اناليزير` | `pymorphy3.units.by_hyphen.HyphenatedWordsAnalyzer` | دالة |
| `باي_مورفي3_ونيتس_حسب_هيفين_هيفيناتيد_كلمات_اناليزير_بارس` | `pymorphy3.units.by_hyphen.HyphenatedWordsAnalyzer.parse` | دالة |
| `باي_مورفي3_ونيتس_حسب_هيفين_هيفيناتيد_كلمات_اناليزير_جلب_ليكسيم` | `pymorphy3.units.by_hyphen.HyphenatedWordsAnalyzer.get_lexeme` | دالة |
| `باي_مورفي3_ونيتس_حسب_هيفين_هيفيناتيد_كلمات_اناليزير_نورماليزيد` | `pymorphy3.units.by_hyphen.HyphenatedWordsAnalyzer.normalized` | دالة |
| `باي_مورفي3_ونيتس_حسب_هيفين_هيفيناتيد_كلمات_اناليزير_ينيت` | `pymorphy3.units.by_hyphen.HyphenatedWordsAnalyzer.init` | دالة |
| `باي_مورفي3_ونيتس_وتيلس_أضف_بارس_يف_نوت_سين` | `pymorphy3.units.utils.add_parse_if_not_seen` | دالة |
| `باي_مورفي3_ونيتس_وتيلس_أضف_تاج_يف_نوت_سين` | `pymorphy3.units.utils.add_tag_if_not_seen` | دالة |
| `باي_مورفي3_ونيتس_وتيلس_ألحق_ميثود` | `pymorphy3.units.utils.append_method` | دالة |
| `باي_مورفي3_ونيتس_وتيلس_ريبلاك_ميثودس_ستاك` | `pymorphy3.units.utils.replace_methods_stack` | دالة |
| `باي_مورفي3_ونيتس_وتيلس_ويث_بريفيكس` | `pymorphy3.units.utils.with_prefix` | دالة |
| `باي_مورفي3_ونيتس_وتيلس_ويث_سوفيكس` | `pymorphy3.units.utils.with_suffix` | دالة |
| `باي_مورفي3_ونيتس_وتيلس_ويثاوت_آخر_ميثود` | `pymorphy3.units.utils.without_last_method` | دالة |
| `باي_مورفي3_ونيتس_وتيلس_ويثاوت_ثابت_بريفيكس` | `pymorphy3.units.utils.without_fixed_prefix` | دالة |
| `باي_مورفي3_ونيتس_وتيلس_ويثاوت_ثابت_سوفيكس` | `pymorphy3.units.utils.without_fixed_suffix` | دالة |
| `باي_مورفي3_ونيتس_ونكن_ونكن_اناليزير` | `pymorphy3.units.unkn.UnknAnalyzer` | دالة |
| `باي_مورفي3_ونيتس_ونكن_ونكن_اناليزير_بارس` | `pymorphy3.units.unkn.UnknAnalyzer.parse` | دالة |
| `باي_مورفي3_ونيتس_ونكن_ونكن_اناليزير_تاج` | `pymorphy3.units.unkn.UnknAnalyzer.tag` | دالة |
| `باي_مورفي3_ونيتس_ونكن_ونكن_اناليزير_جلب_ليكسيم` | `pymorphy3.units.unkn.UnknAnalyzer.get_lexeme` | دالة |
| `باي_مورفي3_ونيتس_ونكن_ونكن_اناليزير_نورماليزيد` | `pymorphy3.units.unkn.UnknAnalyzer.normalized` | دالة |
| `باي_مورفي3_ونيتس_ونكن_ونكن_اناليزير_ينيت` | `pymorphy3.units.unkn.UnknAnalyzer.init` | دالة |
| `باي_مورفي3_اناليزير_مورف_اناليزير_DICT_PATH_ENV_فاريابل` | `pymorphy3.analyzer.MorphAnalyzer.DICT_PATH_ENV_VARIABLE` | ثابت |
| `باي_مورفي3_تاجسيت_سيريليك_وبينكوربورا_تاج_فورمات` | `pymorphy3.tagset.CyrillicOpencorporaTag.FORMAT` | ثابت |
| `باي_مورفي3_تاجسيت_وبينكوربورا_تاج_فورمات` | `pymorphy3.tagset.OpencorporaTag.FORMAT` | ثابت |
| `باي_مورفي3_داوج_بريديكتيون_سوفيكسيس_DAWG_DATA_فورمات` | `pymorphy3.dawg.PredictionSuffixesDAWG.DATA_FORMAT` | ثابت |
| `باي_مورفي3_داوج_كلمات_داوج_DATA_فورمات` | `pymorphy3.dawg.WordsDawg.DATA_FORMAT` | ثابت |
| `باي_مورفي3_داوج_كونديتيونال_بروب_ديست_DAWG_مولتيبلير` | `pymorphy3.dawg.ConditionalProbDistDAWG.MULTIPLIER` | ثابت |
| `باي_مورفي3_داوج_يكستينسيون_افيلابل` | `pymorphy3.dawg.EXTENSION_AVAILABLE` | ثابت |
| `باي_مورفي3_لانج_رو_إعداد_ينيتيال_ليتيرس` | `pymorphy3.lang.ru.config.INITIAL_LETTERS` | ثابت |
| `باي_مورفي3_لانج_رو_ينيتيال_ليتيرس` | `pymorphy3.lang.ru.INITIAL_LETTERS` | ثابت |
| `باي_مورفي3_لانج_وك_إعداد_ينيتيال_ليتيرس` | `pymorphy3.lang.uk.config.INITIAL_LETTERS` | ثابت |
| `باي_مورفي3_لانج_وك_ينيتيال_ليتيرس` | `pymorphy3.lang.uk.INITIAL_LETTERS` | ثابت |
| `باي_مورفي3_وبينكوربورا_قاموس_ستوراج_كورينت_فورمات_فيرسيون` | `pymorphy3.opencorpora_dict.storage.CURRENT_FORMAT_VERSION` | ثابت |
| `باي_مورفي3_وبينكوربورا_قاموس_غلاف_TYPE_تشيكينج` | `pymorphy3.opencorpora_dict.wrapper.TYPE_CHECKING` | ثابت |
| `باي_مورفي3_ونيتس_أساس_TYPE_تشيكينج` | `pymorphy3.units.base.TYPE_CHECKING` | ثابت |
| `باي_مورفي3_ونيتس_ابريفياتيونس_ابريفياتيد_أول_اسم_اناليزير_TAG_باتيرن` | `pymorphy3.units.abbreviations.AbbreviatedFirstNameAnalyzer.TAG_PATTERN` | ثابت |
| `باي_مورفي3_ونيتس_ابريفياتيونس_ابريفياتيد_باترونيميك_اناليزير_TAG_باتيرن` | `pymorphy3.units.abbreviations.AbbreviatedPatronymicAnalyzer.TAG_PATTERN` | ثابت |
| `باي_مورفي3_ونيتس_حسب_شاب_بونكتواتيون_اناليزير_TAG_STR` | `pymorphy3.units.by_shape.PunctuationAnalyzer.TAG_STR` | ثابت |
| `باي_مورفي3_ونيتس_حسب_شاب_بونكتواتيون_اناليزير_TAG_STR_CYR` | `pymorphy3.units.by_shape.PunctuationAnalyzer.TAG_STR_CYR` | ثابت |
| `باي_مورفي3_ونيتس_حسب_شاب_رومان_رقم_اناليزير_TAG_STR` | `pymorphy3.units.by_shape.RomanNumberAnalyzer.TAG_STR` | ثابت |
| `باي_مورفي3_ونيتس_حسب_شاب_رومان_رقم_اناليزير_TAG_STR_CYR` | `pymorphy3.units.by_shape.RomanNumberAnalyzer.TAG_STR_CYR` | ثابت |
| `باي_مورفي3_ونيتس_حسب_شاب_لاتين_اناليزير_TAG_STR` | `pymorphy3.units.by_shape.LatinAnalyzer.TAG_STR` | ثابت |
| `باي_مورفي3_ونيتس_حسب_شاب_لاتين_اناليزير_TAG_STR_CYR` | `pymorphy3.units.by_shape.LatinAnalyzer.TAG_STR_CYR` | ثابت |
| `باي_مورفي3_ونيتس_حسب_هيفين_TYPE_تشيكينج` | `pymorphy3.units.by_hyphen.TYPE_CHECKING` | ثابت |
