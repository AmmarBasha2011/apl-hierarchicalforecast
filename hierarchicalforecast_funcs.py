"""مولّد تلقائياً — مكتبة hierarchicalforecast لـ APL.

مكتبة hierarchicalforecast للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hierarchicalforecast، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HIERARCHICALFORECAST_FUNCS = {
    "هيرارتشيكالفوريكاست_بروبابيليستيك_ميثودس_بوتستراب": "hierarchicalforecast.probabilistic_methods.Bootstrap",
    "هيرارتشيكالفوريكاست_بروبابيليستيك_ميثودس_بوتستراب_جلب_بريديكتيون_كوانتيليس": "hierarchicalforecast.probabilistic_methods.Bootstrap.get_prediction_quantiles",
    "هيرارتشيكالفوريكاست_بروبابيليستيك_ميثودس_بوتستراب_جلب_بريديكتيون_ليفيلس": "hierarchicalforecast.probabilistic_methods.Bootstrap.get_prediction_levels",
    "هيرارتشيكالفوريكاست_بروبابيليستيك_ميثودس_بوتستراب_جلب_سامبليس": "hierarchicalforecast.probabilistic_methods.Bootstrap.get_samples",
    "هيرارتشيكالفوريكاست_بروبابيليستيك_ميثودس_بيرمبو": "hierarchicalforecast.probabilistic_methods.PERMBU",
    "هيرارتشيكالفوريكاست_بروبابيليستيك_ميثودس_بيرمبو_جلب_بريديكتيون_كوانتيليس": "hierarchicalforecast.probabilistic_methods.PERMBU.get_prediction_quantiles",
    "هيرارتشيكالفوريكاست_بروبابيليستيك_ميثودس_بيرمبو_جلب_بريديكتيون_ليفيلس": "hierarchicalforecast.probabilistic_methods.PERMBU.get_prediction_levels",
    "هيرارتشيكالفوريكاست_بروبابيليستيك_ميثودس_بيرمبو_جلب_سامبليس": "hierarchicalforecast.probabilistic_methods.PERMBU.get_samples",
    "هيرارتشيكالفوريكاست_بروبابيليستيك_ميثودس_كوفاريانك_نوع": "hierarchicalforecast.probabilistic_methods.CovarianceType",
    "هيرارتشيكالفوريكاست_بروبابيليستيك_ميثودس_كونفورمال": "hierarchicalforecast.probabilistic_methods.Conformal",
    "هيرارتشيكالفوريكاست_بروبابيليستيك_ميثودس_كونفورمال_جلب_بريديكتيون_كوانتيليس": "hierarchicalforecast.probabilistic_methods.Conformal.get_prediction_quantiles",
    "هيرارتشيكالفوريكاست_بروبابيليستيك_ميثودس_كونفورمال_جلب_بريديكتيون_ليفيلس": "hierarchicalforecast.probabilistic_methods.Conformal.get_prediction_levels",
    "هيرارتشيكالفوريكاست_بروبابيليستيك_ميثودس_كونفورمال_جلب_سامبليس": "hierarchicalforecast.probabilistic_methods.Conformal.get_samples",
    "هيرارتشيكالفوريكاست_بروبابيليستيك_ميثودس_نورماليتي": "hierarchicalforecast.probabilistic_methods.Normality",
    "هيرارتشيكالفوريكاست_بروبابيليستيك_ميثودس_نورماليتي_جلب_بريديكتيون_كوانتيليس": "hierarchicalforecast.probabilistic_methods.Normality.get_prediction_quantiles",
    "هيرارتشيكالفوريكاست_بروبابيليستيك_ميثودس_نورماليتي_جلب_بريديكتيون_ليفيلس": "hierarchicalforecast.probabilistic_methods.Normality.get_prediction_levels",
    "هيرارتشيكالفوريكاست_بروبابيليستيك_ميثودس_نورماليتي_جلب_سامبليس": "hierarchicalforecast.probabilistic_methods.Normality.get_samples",
    "هيرارتشيكالفوريكاست_كور_هيرارتشيكال_ريكونسيلياتيون": "hierarchicalforecast.core.HierarchicalReconciliation",
    "هيرارتشيكالفوريكاست_كور_هيرارتشيكال_ريكونسيلياتيون_بوتستراب_ريكونسيل": "hierarchicalforecast.core.HierarchicalReconciliation.bootstrap_reconcile",
    "هيرارتشيكالفوريكاست_كور_هيرارتشيكال_ريكونسيلياتيون_ريكونسيل": "hierarchicalforecast.core.HierarchicalReconciliation.reconcile",
    "هيرارتشيكالفوريكاست_ميثودس_ERM": "hierarchicalforecast.methods.ERM",
    "هيرارتشيكالفوريكاست_ميثودس_ERM_فيت": "hierarchicalforecast.methods.ERM.fit",
    "هيرارتشيكالفوريكاست_ميثودس_ERM_فيت_بريديكت": "hierarchicalforecast.methods.ERM.fit_predict",
    "هيرارتشيكالفوريكاست_ميثودس_H_ريكونسيلير": "hierarchicalforecast.methods.HReconciler",
    "هيرارتشيكالفوريكاست_ميثودس_H_ريكونسيلير_بريديكت": "hierarchicalforecast.methods.HReconciler.predict",
    "هيرارتشيكالفوريكاست_ميثودس_H_ريكونسيلير_عينة": "hierarchicalforecast.methods.HReconciler.sample",
    "هيرارتشيكالفوريكاست_ميثودس_H_ريكونسيلير_فيت": "hierarchicalforecast.methods.HReconciler.fit",
    "هيرارتشيكالفوريكاست_ميثودس_H_ريكونسيلير_فيت_بريديكت": "hierarchicalforecast.methods.HReconciler.fit_predict",
    "هيرارتشيكالفوريكاست_ميثودس_أدنى_تراك": "hierarchicalforecast.methods.MinTrace",
    "هيرارتشيكالفوريكاست_ميثودس_أدنى_تراك_سبارس": "hierarchicalforecast.methods.MinTraceSparse",
    "هيرارتشيكالفوريكاست_ميثودس_أدنى_تراك_سبارس_فيت": "hierarchicalforecast.methods.MinTraceSparse.fit",
    "هيرارتشيكالفوريكاست_ميثودس_أدنى_تراك_فيت": "hierarchicalforecast.methods.MinTrace.fit",
    "هيرارتشيكالفوريكاست_ميثودس_أدنى_تراك_فيت_بريديكت": "hierarchicalforecast.methods.MinTrace.fit_predict",
    "هيرارتشيكالفوريكاست_ميثودس_بوتوم_وب": "hierarchicalforecast.methods.BottomUp",
    "هيرارتشيكالفوريكاست_ميثودس_بوتوم_وب_سبارس": "hierarchicalforecast.methods.BottomUpSparse",
    "هيرارتشيكالفوريكاست_ميثودس_بوتوم_وب_فيت": "hierarchicalforecast.methods.BottomUp.fit",
    "هيرارتشيكالفوريكاست_ميثودس_بوتوم_وب_فيت_بريديكت": "hierarchicalforecast.methods.BottomUp.fit_predict",
    "هيرارتشيكالفوريكاست_ميثودس_توب_دون": "hierarchicalforecast.methods.TopDown",
    "هيرارتشيكالفوريكاست_ميثودس_توب_دون_سبارس": "hierarchicalforecast.methods.TopDownSparse",
    "هيرارتشيكالفوريكاست_ميثودس_توب_دون_سبارس_فيت_بريديكت": "hierarchicalforecast.methods.TopDownSparse.fit_predict",
    "هيرارتشيكالفوريكاست_ميثودس_توب_دون_فيت": "hierarchicalforecast.methods.TopDown.fit",
    "هيرارتشيكالفوريكاست_ميثودس_توب_دون_فيت_بريديكت": "hierarchicalforecast.methods.TopDown.fit_predict",
    "هيرارتشيكالفوريكاست_ميثودس_ميدل_اوت": "hierarchicalforecast.methods.MiddleOut",
    "هيرارتشيكالفوريكاست_ميثودس_ميدل_اوت_بريديكت": "hierarchicalforecast.methods.MiddleOut.predict",
    "هيرارتشيكالفوريكاست_ميثودس_ميدل_اوت_سبارس": "hierarchicalforecast.methods.MiddleOutSparse",
    "هيرارتشيكالفوريكاست_ميثودس_ميدل_اوت_سبارس_فيت_بريديكت": "hierarchicalforecast.methods.MiddleOutSparse.fit_predict",
    "هيرارتشيكالفوريكاست_ميثودس_ميدل_اوت_فيت": "hierarchicalforecast.methods.MiddleOut.fit",
    "هيرارتشيكالفوريكاست_ميثودس_ميدل_اوت_فيت_بريديكت": "hierarchicalforecast.methods.MiddleOut.fit_predict",
    "هيرارتشيكالفوريكاست_ميثودس_وبتيمال_كومبيناتيون": "hierarchicalforecast.methods.OptimalCombination",
    "هيرارتشيكالفوريكاست_وتيلس_S_ماتريكس": "hierarchicalforecast.utils.SMatrix",
    "هيرارتشيكالفوريكاست_وتيلس_S_ماتريكس_إلى_دينس": "hierarchicalforecast.utils.SMatrix.to_dense",
    "هيرارتشيكالفوريكاست_وتيلس_S_ماتريكس_إلى_سبارس": "hierarchicalforecast.utils.SMatrix.to_sparse",
    "هيرارتشيكالفوريكاست_وتيلس_S_ماتريكس_إلى_فرام": "hierarchicalforecast.utils.SMatrix.to_frame",
    "هيرارتشيكالفوريكاست_وتيلس_S_ماتريكس_إلى_كسر": "hierarchicalforecast.utils.SMatrix.to_csr",
    "هيرارتشيكالفوريكاست_وتيلس_S_ماتريكس_امسح_ذاكرة_مؤقتة": "hierarchicalforecast.utils.SMatrix.clear_cache",
    "هيرارتشيكالفوريكاست_وتيلس_S_ماتريكس_تشيك_بوتوم_يدينتيتي": "hierarchicalforecast.utils.SMatrix.check_bottom_identity",
    "هيرارتشيكالفوريكاست_وتيلس_اجريجات": "hierarchicalforecast.utils.aggregate",
    "هيرارتشيكالفوريكاست_وتيلس_اجريجات_تيمبورال": "hierarchicalforecast.utils.aggregate_temporal",
    "هيرارتشيكالفوريكاست_وتيلس_جلب_كروس_تيمبورال_تاجس": "hierarchicalforecast.utils.get_cross_temporal_tags",
    "هيرارتشيكالفوريكاست_وتيلس_جلب_نوم_ثريدس": "hierarchicalforecast.utils.get_num_threads",
    "هيرارتشيكالفوريكاست_وتيلس_سامبليس_إلى_كوانتيليس_دف": "hierarchicalforecast.utils.samples_to_quantiles_df",
    "هيرارتشيكالفوريكاست_وتيلس_ضبط_نوم_ثريدس": "hierarchicalforecast.utils.set_num_threads",
    "هيرارتشيكالفوريكاست_وتيلس_كوانتيليس_إلى_اوتبوتس": "hierarchicalforecast.utils.quantiles_to_outputs",
    "هيرارتشيكالفوريكاست_وتيلس_كود_تيمير": "hierarchicalforecast.utils.CodeTimer",
    "هيرارتشيكالفوريكاست_وتيلس_ليفيل_إلى_اوتبوتس": "hierarchicalforecast.utils.level_to_outputs",
    "هيرارتشيكالفوريكاست_وتيلس_ماك_فوتور_داتافرام": "hierarchicalforecast.utils.make_future_dataframe",
    "هيرارتشيكالفوريكاست_وتيلس_هل_ستريكتلي_هيرارتشيكال": "hierarchicalforecast.utils.is_strictly_hierarchical",
    "هيرارتشيكالفوريكاست_وتيلس_هيرارتشيكال_بلوت": "hierarchicalforecast.utils.HierarchicalPlot",
    "هيرارتشيكالفوريكاست_وتيلس_هيرارتشيكال_بلوت_بلوت_سومينج_ماتريكس": "hierarchicalforecast.utils.HierarchicalPlot.plot_summing_matrix",
    "هيرارتشيكالفوريكاست_وتيلس_هيرارتشيكال_بلوت_بلوت_سيريس": "hierarchicalforecast.utils.HierarchicalPlot.plot_series",
    "هيرارتشيكالفوريكاست_وتيلس_هيرارتشيكال_بلوت_بلوت_هيرارتشيكال_بريديكتيونس_جاب": "hierarchicalforecast.utils.HierarchicalPlot.plot_hierarchical_predictions_gap",
    "هيرارتشيكالفوريكاست_وتيلس_هيرارتشيكال_بلوت_بلوت_هيرارتشيكالي_لينكيد_سيريس": "hierarchicalforecast.utils.HierarchicalPlot.plot_hierarchically_linked_series",
    "هيرارتشيكالفوريكاست_يفالواتيون_يفالوات": "hierarchicalforecast.evaluation.evaluate",
}

HIERARCHICALFORECAST_CONSTS = {
    "هيرارتشيكالفوريكاست_بروبابيليستيك_ميثودس_كوفاريانك_نوع_FULL": "hierarchicalforecast.probabilistic_methods.CovarianceType.FULL",
    "هيرارتشيكالفوريكاست_بروبابيليستيك_ميثودس_كوفاريانك_نوع_دياجونال": "hierarchicalforecast.probabilistic_methods.CovarianceType.DIAGONAL",
    "هيرارتشيكالفوريكاست_بروبابيليستيك_ميثودس_كوفاريانك_نوع_شرينك": "hierarchicalforecast.probabilistic_methods.CovarianceType.SHRINK",
}

IMPORT_MODULES = ['hierarchicalforecast', 'hierarchicalforecast.core', 'hierarchicalforecast.evaluation', 'hierarchicalforecast.methods', 'hierarchicalforecast.probabilistic_methods', 'hierarchicalforecast.utils']
IMPORT_CHECK = r"(?<![\w.])(?:hierarchicalforecast)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HIERARCHICALFORECAST_HELP = [
    "# hierarchicalforecast - مكتبة hierarchicalforecast للغة APL",
]

_HIERARCHICALFORECAST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hierarchicalforecast_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HIERARCHICALFORECAST_CONSTS:
        return HIERARCHICALFORECAST_CONSTS[word]
    if word in HIERARCHICALFORECAST_FUNCS:
        return HIERARCHICALFORECAST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HIERARCHICALFORECAST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HIERARCHICALFORECAST_TOKEN.sub(_hierarchicalforecast_replace, text)
