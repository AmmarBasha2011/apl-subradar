"""مولّد تلقائياً — مكتبة subradar لـ APL.

مكتبة subradar للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية subradar، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SUBRADAR_FUNCS = {
    "سوبرادار_راوغنيس_سبيكتروم": "subradar.roughness.spectrum",
    "سوبرادار_سورفاك_جريما_2012": "subradar.surface.grima2012",
    "سوبرادار_سورفاك_جك": "subradar.surface.gcc",
    "سوبرادار_سورفاك_ديتيكتور": "subradar.surface.detector",
    "سوبرادار_سورفاك_ماكسيموم": "subradar.surface.maximum",
    "سوبرادار_سورفاك_ماوجينوت_2010": "subradar.surface.mouginot2010",
    "سوبرادار_سيمولاتيون_ترينتو_ريسولتس": "subradar.simulation.trento.Results",
    "سوبرادار_سيمولاتيون_ترينتو_ريسولتس_اقرأ_تراجيكتوري": "subradar.simulation.trento.Results.read_trajectory",
    "سوبرادار_سيمولاتيون_ترينتو_ريسولتس_اقرأ_جيويليكتريك": "subradar.simulation.trento.Results.read_geoelectric",
    "سوبرادار_سيمولاتيون_ترينتو_ريسولتس_اقرأ_سيمولاتيون": "subradar.simulation.trento.Results.read_simulation",
    "سوبرادار_سيمولاتيون_ترينتو_ريسولتس_اقرأ_فرام": "subradar.simulation.trento.Results.read_frame",
    "سوبرادار_سيمولاتيون_ترينتو_ريسولتس_بلوت_تراجيكتوري": "subradar.simulation.trento.Results.plot_trajectory",
    "سوبرادار_سيمولاتيون_ترينتو_ريسولتس_بلوت_رادارجرام": "subradar.simulation.trento.Results.plot_radargram",
    "سوبرادار_سيمولاتيون_ترينتو_ريسولتس_بلوت_فرام": "subradar.simulation.trento.Results.plot_frame",
    "سوبرادار_سيمولاتيون_ترينتو_ريسولتس_ديم": "subradar.simulation.trento.Results.dem",
    "سوبرادار_سيمولاتيون_ترينتو_ريسولتس_رادارجرام": "subradar.simulation.trento.Results.radargram",
    "سوبرادار_سيمولاتيون_ترينتو_ريسولتس_سورفاك": "subradar.simulation.trento.Results.surface",
    "سوبرادار_سيمولاتيون_ترينتو_ريسولتس_فرام_فيليناميس": "subradar.simulation.trento.Results.frame_filenames",
    "سوبرادار_سيمولاتيون_ترينتو_ريسولتس_كسي": "subradar.simulation.trento.Results.xy",
    "سوبرادار_سيمولاتيون_ترينتو_ريسولتس_لودمات": "subradar.simulation.trento.Results.loadmat",
    "سوبرادار_فراكتال_د_B": "subradar.fractal.dB",
    "سوبرادار_فراكتال_ديج_2_فراك": "subradar.fractal.deg2frac",
    "سوبرادار_فراكتال_سكاتيرينج": "subradar.fractal.Scattering",
    "سوبرادار_فراكتال_سكاتيرينج_RM_س": "subradar.fractal.Scattering.RMSs",
    "سوبرادار_فراكتال_سكاتيرينج_RM_سد": "subradar.fractal.Scattering.RMSd",
    "سوبرادار_فراكتال_سكاتيرينج_RM_ش": "subradar.fractal.Scattering.RMSh",
    "سوبرادار_فراكتال_سكاتيرينج_إجمالي_RCS": "subradar.fractal.Scattering.total_RCS",
    "سوبرادار_فراكتال_سكاتيرينج_بولسيليميتيد_فوتبرينت": "subradar.fractal.Scattering.pulselimited_footprint",
    "سوبرادار_فراكتال_سكاتيرينج_جيوميتريك_لوس": "subradar.fractal.Scattering.geometric_loss",
    "سوبرادار_فراكتال_سكاتيرينج_فريسنيل_زون": "subradar.fractal.Scattering.fresnel_zone",
    "سوبرادار_فراكتال_سكاتيرينج_فلات_RCS": "subradar.fractal.Scattering.flat_RCS",
    "سوبرادار_فراكتال_سكاتيرينج_كوهيرينت_RCS": "subradar.fractal.Scattering.coherent_RCS",
    "سوبرادار_فراكتال_سكاتيرينج_كوهيرينت_يفيكتيف_راديوس": "subradar.fractal.Scattering.coherent_effective_radius",
    "سوبرادار_فراكتال_سكاتيرينج_ينكوهيرينت_RCS": "subradar.fractal.Scattering.incoherent_RCS",
    "سوبرادار_فراكتال_سكاتيرينج_ينكوهيرينت_حد_راديوس": "subradar.fractal.Scattering.incoherent_limit_radius",
    "سوبرادار_فراكتال_فراك_2_ديج": "subradar.fractal.frac2deg",
    "سوبرادار_فيلتيرينج_بولس_كومبريسيون": "subradar.filtering.pulse_compression",
    "سوبرادار_كلاسديف_راوغنيس": "subradar.Classdef.Roughness",
    "سوبرادار_كلاسديف_سيجنال": "subradar.Classdef.Signal",
    "سوبرادار_كلاسديف_فريسنيل": "subradar.Classdef.Fresnel",
    "سوبرادار_وتيلس_R": "subradar.utils.R",
    "سوبرادار_وتيلس_R_ف": "subradar.utils.R_v",
    "سوبرادار_وتيلس_R_ه": "subradar.utils.R_h",
    "سوبرادار_وتيلس_T_ف": "subradar.utils.T_v",
    "سوبرادار_وتيلس_T_ه": "subradar.utils.T_h",
    "سوبرادار_وتيلس_ثيتا_ت_2_ي": "subradar.utils.theta_t2i",
    "سوبرادار_وتيلس_ثيتا_ي_2_ت": "subradar.utils.theta_i2t",
    "سوبرادار_وتيلس_جك": "subradar.utils.gcc",
    "سوبرادار_وتيلس_جيو_لوس": "subradar.utils.geo_loss",
    "سوبرادار_وتيلس_ديج_2_راد": "subradar.utils.deg2rad",
    "سوبرادار_وتيلس_راد_2_ديج": "subradar.utils.rad2deg",
    "سوبرادار_وتيلس_فوتبرينت_راد_بولس": "subradar.utils.footprint_rad_pulse",
    "سوبرادار_وتيلس_فوتبرينت_راد_بيم": "subradar.utils.footprint_rad_beam",
    "سوبرادار_وتيلس_فوتبرينت_راد_فريسنيل": "subradar.utils.footprint_rad_fresnel",
    "سوبرادار_وتيلس_وف_2_وك": "subradar.utils.wf2wk",
    "سوبرادار_وتيلس_وف_2_ول": "subradar.utils.wf2wl",
    "سوبرادار_وتيلس_وك_2_فيك": "subradar.utils.wk2vec",
    "سوبرادار_وتيلس_ول_2_وف": "subradar.utils.wl2wf",
    "سوبرادار_وتيلس_ول_2_وك": "subradar.utils.wl2wk",
    "سوبرادار_وتيلس_يبمو_2_ن": "subradar.utils.epmu2n",
    "سوبرادار_يم_سمال_M": "subradar.iem.Small_M",
    "سوبرادار_يم_سمال_S": "subradar.iem.Small_S",
    "سوبرادار_يم_سمال_S_F_مجموع": "subradar.iem.Small_S.F_sum",
    "سوبرادار_يم_سمال_S_I": "subradar.iem.Small_S.I",
    "سوبرادار_يم_سمال_S_فت": "subradar.iem.Small_S.Ft",
    "سوبرادار_يم_سمال_S_ن_RCS": "subradar.iem.Small_S.nRCS",
    "سوبرادار_يم_سمال_S_يت": "subradar.iem.Small_S.It",
    "سوبرادار_يم_كومون": "subradar.iem.Common",
    "سوبرادار_يم_كومون_ف": "subradar.iem.Common.f",
    "سوبرادار_يم_كومون_فت": "subradar.iem.Common.ft",
    "سوبرادار_يم_لارج_M": "subradar.iem.Large_M",
    "سوبرادار_يم_لارج_S": "subradar.iem.Large_S",
    "سوبرادار_ينفيرت_بوير_2_سرف_نورمينك": "subradar.invert.power2srf_norminc",
    "سوبرادار_ينفيرت_سرف_2_بوير_نورمينك": "subradar.invert.srf2power_norminc",
}

SUBRADAR_CONSTS = {
    "سوبرادار_كلاسديف_NAN": "subradar.Classdef.NAN",
}

IMPORT_MODULES = ['subradar', 'subradar.Classdef', 'subradar.filtering', 'subradar.fractal', 'subradar.iem', 'subradar.invert', 'subradar.roughness', 'subradar.simulation.trento', 'subradar.surface', 'subradar.utils']
IMPORT_CHECK = r"(?<![\w.])(?:subradar)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SUBRADAR_HELP = [
    "# subradar - مكتبة subradar للغة APL",
]

_SUBRADAR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _subradar_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SUBRADAR_CONSTS:
        return SUBRADAR_CONSTS[word]
    if word in SUBRADAR_FUNCS:
        return SUBRADAR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SUBRADAR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SUBRADAR_TOKEN.sub(_subradar_replace, text)
