Last updated: 2026-12-08

# مكتبة subradar للغة APL

مكتبة subradar للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `subradar`.

## التثبيت

```
عمار مكتبة تحميل subradar
```

أو من داخل مشروعك:

```apl
استورد subradar
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `subradar`، فلازم تكون متسطبة:

```
pip install subradar
```

## الكلمات اللي بتضيفها

**75 عنصراً عربياً** (الدوال: 74، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سوبرادار_راوغنيس_سبيكتروم` | `subradar.roughness.spectrum` | دالة |
| `سوبرادار_سورفاك_جريما_2012` | `subradar.surface.grima2012` | دالة |
| `سوبرادار_سورفاك_جك` | `subradar.surface.gcc` | دالة |
| `سوبرادار_سورفاك_ديتيكتور` | `subradar.surface.detector` | دالة |
| `سوبرادار_سورفاك_ماكسيموم` | `subradar.surface.maximum` | دالة |
| `سوبرادار_سورفاك_ماوجينوت_2010` | `subradar.surface.mouginot2010` | دالة |
| `سوبرادار_سيمولاتيون_ترينتو_ريسولتس` | `subradar.simulation.trento.Results` | دالة |
| `سوبرادار_سيمولاتيون_ترينتو_ريسولتس_اقرأ_تراجيكتوري` | `subradar.simulation.trento.Results.read_trajectory` | دالة |
| `سوبرادار_سيمولاتيون_ترينتو_ريسولتس_اقرأ_جيويليكتريك` | `subradar.simulation.trento.Results.read_geoelectric` | دالة |
| `سوبرادار_سيمولاتيون_ترينتو_ريسولتس_اقرأ_سيمولاتيون` | `subradar.simulation.trento.Results.read_simulation` | دالة |
| `سوبرادار_سيمولاتيون_ترينتو_ريسولتس_اقرأ_فرام` | `subradar.simulation.trento.Results.read_frame` | دالة |
| `سوبرادار_سيمولاتيون_ترينتو_ريسولتس_بلوت_تراجيكتوري` | `subradar.simulation.trento.Results.plot_trajectory` | دالة |
| `سوبرادار_سيمولاتيون_ترينتو_ريسولتس_بلوت_رادارجرام` | `subradar.simulation.trento.Results.plot_radargram` | دالة |
| `سوبرادار_سيمولاتيون_ترينتو_ريسولتس_بلوت_فرام` | `subradar.simulation.trento.Results.plot_frame` | دالة |
| `سوبرادار_سيمولاتيون_ترينتو_ريسولتس_ديم` | `subradar.simulation.trento.Results.dem` | دالة |
| `سوبرادار_سيمولاتيون_ترينتو_ريسولتس_رادارجرام` | `subradar.simulation.trento.Results.radargram` | دالة |
| `سوبرادار_سيمولاتيون_ترينتو_ريسولتس_سورفاك` | `subradar.simulation.trento.Results.surface` | دالة |
| `سوبرادار_سيمولاتيون_ترينتو_ريسولتس_فرام_فيليناميس` | `subradar.simulation.trento.Results.frame_filenames` | دالة |
| `سوبرادار_سيمولاتيون_ترينتو_ريسولتس_كسي` | `subradar.simulation.trento.Results.xy` | دالة |
| `سوبرادار_سيمولاتيون_ترينتو_ريسولتس_لودمات` | `subradar.simulation.trento.Results.loadmat` | دالة |
| `سوبرادار_فراكتال_د_B` | `subradar.fractal.dB` | دالة |
| `سوبرادار_فراكتال_ديج_2_فراك` | `subradar.fractal.deg2frac` | دالة |
| `سوبرادار_فراكتال_سكاتيرينج` | `subradar.fractal.Scattering` | دالة |
| `سوبرادار_فراكتال_سكاتيرينج_RM_س` | `subradar.fractal.Scattering.RMSs` | دالة |
| `سوبرادار_فراكتال_سكاتيرينج_RM_سد` | `subradar.fractal.Scattering.RMSd` | دالة |
| `سوبرادار_فراكتال_سكاتيرينج_RM_ش` | `subradar.fractal.Scattering.RMSh` | دالة |
| `سوبرادار_فراكتال_سكاتيرينج_إجمالي_RCS` | `subradar.fractal.Scattering.total_RCS` | دالة |
| `سوبرادار_فراكتال_سكاتيرينج_بولسيليميتيد_فوتبرينت` | `subradar.fractal.Scattering.pulselimited_footprint` | دالة |
| `سوبرادار_فراكتال_سكاتيرينج_جيوميتريك_لوس` | `subradar.fractal.Scattering.geometric_loss` | دالة |
| `سوبرادار_فراكتال_سكاتيرينج_فريسنيل_زون` | `subradar.fractal.Scattering.fresnel_zone` | دالة |
| `سوبرادار_فراكتال_سكاتيرينج_فلات_RCS` | `subradar.fractal.Scattering.flat_RCS` | دالة |
| `سوبرادار_فراكتال_سكاتيرينج_كوهيرينت_RCS` | `subradar.fractal.Scattering.coherent_RCS` | دالة |
| `سوبرادار_فراكتال_سكاتيرينج_كوهيرينت_يفيكتيف_راديوس` | `subradar.fractal.Scattering.coherent_effective_radius` | دالة |
| `سوبرادار_فراكتال_سكاتيرينج_ينكوهيرينت_RCS` | `subradar.fractal.Scattering.incoherent_RCS` | دالة |
| `سوبرادار_فراكتال_سكاتيرينج_ينكوهيرينت_حد_راديوس` | `subradar.fractal.Scattering.incoherent_limit_radius` | دالة |
| `سوبرادار_فراكتال_فراك_2_ديج` | `subradar.fractal.frac2deg` | دالة |
| `سوبرادار_فيلتيرينج_بولس_كومبريسيون` | `subradar.filtering.pulse_compression` | دالة |
| `سوبرادار_كلاسديف_راوغنيس` | `subradar.Classdef.Roughness` | دالة |
| `سوبرادار_كلاسديف_سيجنال` | `subradar.Classdef.Signal` | دالة |
| `سوبرادار_كلاسديف_فريسنيل` | `subradar.Classdef.Fresnel` | دالة |
| `سوبرادار_وتيلس_R` | `subradar.utils.R` | دالة |
| `سوبرادار_وتيلس_R_ف` | `subradar.utils.R_v` | دالة |
| `سوبرادار_وتيلس_R_ه` | `subradar.utils.R_h` | دالة |
| `سوبرادار_وتيلس_T_ف` | `subradar.utils.T_v` | دالة |
| `سوبرادار_وتيلس_T_ه` | `subradar.utils.T_h` | دالة |
| `سوبرادار_وتيلس_ثيتا_ت_2_ي` | `subradar.utils.theta_t2i` | دالة |
| `سوبرادار_وتيلس_ثيتا_ي_2_ت` | `subradar.utils.theta_i2t` | دالة |
| `سوبرادار_وتيلس_جك` | `subradar.utils.gcc` | دالة |
| `سوبرادار_وتيلس_جيو_لوس` | `subradar.utils.geo_loss` | دالة |
| `سوبرادار_وتيلس_ديج_2_راد` | `subradar.utils.deg2rad` | دالة |
| `سوبرادار_وتيلس_راد_2_ديج` | `subradar.utils.rad2deg` | دالة |
| `سوبرادار_وتيلس_فوتبرينت_راد_بولس` | `subradar.utils.footprint_rad_pulse` | دالة |
| `سوبرادار_وتيلس_فوتبرينت_راد_بيم` | `subradar.utils.footprint_rad_beam` | دالة |
| `سوبرادار_وتيلس_فوتبرينت_راد_فريسنيل` | `subradar.utils.footprint_rad_fresnel` | دالة |
| `سوبرادار_وتيلس_وف_2_وك` | `subradar.utils.wf2wk` | دالة |
| `سوبرادار_وتيلس_وف_2_ول` | `subradar.utils.wf2wl` | دالة |
| `سوبرادار_وتيلس_وك_2_فيك` | `subradar.utils.wk2vec` | دالة |
| `سوبرادار_وتيلس_ول_2_وف` | `subradar.utils.wl2wf` | دالة |
| `سوبرادار_وتيلس_ول_2_وك` | `subradar.utils.wl2wk` | دالة |
| `سوبرادار_وتيلس_يبمو_2_ن` | `subradar.utils.epmu2n` | دالة |
| `سوبرادار_يم_سمال_M` | `subradar.iem.Small_M` | دالة |
| `سوبرادار_يم_سمال_S` | `subradar.iem.Small_S` | دالة |
| `سوبرادار_يم_سمال_S_F_مجموع` | `subradar.iem.Small_S.F_sum` | دالة |
| `سوبرادار_يم_سمال_S_I` | `subradar.iem.Small_S.I` | دالة |
| `سوبرادار_يم_سمال_S_فت` | `subradar.iem.Small_S.Ft` | دالة |
| `سوبرادار_يم_سمال_S_ن_RCS` | `subradar.iem.Small_S.nRCS` | دالة |
| `سوبرادار_يم_سمال_S_يت` | `subradar.iem.Small_S.It` | دالة |
| `سوبرادار_يم_كومون` | `subradar.iem.Common` | دالة |
| `سوبرادار_يم_كومون_ف` | `subradar.iem.Common.f` | دالة |
| `سوبرادار_يم_كومون_فت` | `subradar.iem.Common.ft` | دالة |
| `سوبرادار_يم_لارج_M` | `subradar.iem.Large_M` | دالة |
| `سوبرادار_يم_لارج_S` | `subradar.iem.Large_S` | دالة |
| `سوبرادار_ينفيرت_بوير_2_سرف_نورمينك` | `subradar.invert.power2srf_norminc` | دالة |
| `سوبرادار_ينفيرت_سرف_2_بوير_نورمينك` | `subradar.invert.srf2power_norminc` | دالة |
| `سوبرادار_كلاسديف_NAN` | `subradar.Classdef.NAN` | ثابت |
