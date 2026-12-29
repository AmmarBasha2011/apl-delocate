Last updated: 2026-12-05

# مكتبة delocate للغة APL

مكتبة delocate للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `delocate`.

## التثبيت

```
عمار مكتبة تحميل delocate
```

أو من داخل مشروعك:

```apl
استورد delocate
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `delocate`، فلازم تكون متسطبة:

```
pip install delocate
```

## الكلمات اللي بتضيفها

**68 عنصراً عربياً** (الدوال: 64، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديلوكات_بكجينفو_اقرأ_بكج_معلومات` | `delocate.pkginfo.read_pkg_info` | دالة |
| `ديلوكات_بكجينفو_اقرأ_بكج_معلومات_بايتات` | `delocate.pkginfo.read_pkg_info_bytes` | دالة |
| `ديلوكات_بكجينفو_اكتب_بكج_معلومات` | `delocate.pkginfo.write_pkg_info` | دالة |
| `ديلوكات_تمبديرس_تيمبوراري_ديريكتوري` | `delocate.tmpdirs.TemporaryDirectory` | دالة |
| `ديلوكات_تمبديرس_تيمبوراري_ديريكتوري_كلينوب` | `delocate.tmpdirs.TemporaryDirectory.cleanup` | دالة |
| `ديلوكات_تمبديرس_ين_تيمبوراري_ديريكتوري` | `delocate.tmpdirs.InTemporaryDirectory` | دالة |
| `ديلوكات_تمبديرس_ين_جيفين_ديريكتوري` | `delocate.tmpdirs.InGivenDirectory` | دالة |
| `ديلوكات_تولس_اضمم_2_دير` | `delocate.tools.zip2dir` | دالة |
| `ديلوكات_تولس_بارس_ينستال_اسم` | `delocate.tools.parse_install_name` | دالة |
| `ديلوكات_تولس_باك_تيك` | `delocate.tools.back_tick` | دالة |
| `ديلوكات_تولس_تشمود_بيرمس` | `delocate.tools.chmod_perms` | دالة |
| `ديلوكات_تولس_جد_باكاج_ديرس` | `delocate.tools.find_package_dirs` | دالة |
| `ديلوكات_تولس_جلب_ارتشس` | `delocate.tools.get_archs` | دالة |
| `ديلوكات_تولس_جلب_رباثس` | `delocate.tools.get_rpaths` | دالة |
| `ديلوكات_تولس_جلب_ينستال_ناميس` | `delocate.tools.get_install_names` | دالة |
| `ديلوكات_تولس_جلب_ينستال_يد` | `delocate.tools.get_install_id` | دالة |
| `ديلوكات_تولس_جلب_ينفيرونمينت_فاريابل_باثس` | `delocate.tools.get_environment_variable_paths` | دالة |
| `ديلوكات_تولس_دير_2_اضمم` | `delocate.tools.dir2zip` | دالة |
| `ديلوكات_تولس_فاليدات_سيجناتور` | `delocate.tools.validate_signature` | دالة |
| `ديلوكات_تولس_فريد_حسب_فهرس` | `delocate.tools.unique_by_index` | دالة |
| `ديلوكات_تولس_كمب_كونتينتس` | `delocate.tools.cmp_contents` | دالة |
| `ديلوكات_تولس_ليبو_فوس` | `delocate.tools.lipo_fuse` | دالة |
| `ديلوكات_تولس_ينستال_اسم_خطأ` | `delocate.tools.InstallNameError` | دالة |
| `ديلوكات_تولس_ينسور_بيرميسيونس` | `delocate.tools.ensure_permissions` | دالة |
| `ديلوكات_ديلوكاتينج_انسخ_ريكورس` | `delocate.delocating.copy_recurse` | دالة |
| `ديلوكات_ديلوكاتينج_باتش_وهيل` | `delocate.delocating.patch_wheel` | دالة |
| `ديلوكات_ديلوكاتينج_بادس_ريبورت` | `delocate.delocating.bads_report` | دالة |
| `ديلوكات_ديلوكاتينج_تشيك_ارتشس` | `delocate.delocating.check_archs` | دالة |
| `ديلوكات_ديلوكاتينج_ديلوكات_تري_ليبس` | `delocate.delocating.delocate_tree_libs` | دالة |
| `ديلوكات_ديلوكاتينج_ديلوكات_مسار` | `delocate.delocating.delocate_path` | دالة |
| `ديلوكات_ديلوكاتينج_ديلوكات_وهيل` | `delocate.delocating.delocate_wheel` | دالة |
| `ديلوكات_ديلوكاتينج_صفّي_سيستيم_ليبس` | `delocate.delocating.filter_system_libs` | دالة |
| `ديلوكات_فوس_فوس_تريس` | `delocate.fuse.fuse_trees` | دالة |
| `ديلوكات_فوس_فوس_وهيلس` | `delocate.fuse.fuse_wheels` | دالة |
| `ديلوكات_كمد_ديلوكات_ادبلات_مين` | `delocate.cmd.delocate_addplat.main` | دالة |
| `ديلوكات_كمد_ديلوكات_باتش_مين` | `delocate.cmd.delocate_patch.main` | دالة |
| `ديلوكات_كمد_ديلوكات_فوس_مين` | `delocate.cmd.delocate_fuse.main` | دالة |
| `ديلوكات_كمد_ديلوكات_ليستديبس_مين` | `delocate.cmd.delocate_listdeps.main` | دالة |
| `ديلوكات_كمد_ديلوكات_مسار_مين` | `delocate.cmd.delocate_path.main` | دالة |
| `ديلوكات_كمد_ديلوكات_ميرج_مين` | `delocate.cmd.delocate_merge.main` | دالة |
| `ديلوكات_كمد_ديلوكات_وهيل_مين` | `delocate.cmd.delocate_wheel.main` | دالة |
| `ديلوكات_كمد_كومون_جلوب_باثس` | `delocate.cmd.common.glob_paths` | دالة |
| `ديلوكات_كمد_كومون_ديلوكات_ارجس` | `delocate.cmd.common.DelocateArgs` | دالة |
| `ديلوكات_كمد_كومون_ديلوكات_قيم` | `delocate.cmd.common.delocate_values` | دالة |
| `ديلوكات_كمد_كومون_فيربوسيتي_إعداد` | `delocate.cmd.common.verbosity_config` | دالة |
| `ديلوكات_ليبسانا_تري_ليبس` | `delocate.libsana.tree_libs` | دالة |
| `ديلوكات_ليبسانا_تري_ليبس_فروم_ديريكتوري` | `delocate.libsana.tree_libs_from_directory` | دالة |
| `ديلوكات_ليبسانا_جلب_بريفيكس_ستريبير` | `delocate.libsana.get_prefix_stripper` | دالة |
| `ديلوكات_ليبسانا_جلب_ديبيندينسيس` | `delocate.libsana.get_dependencies` | دالة |
| `ديلوكات_ليبسانا_جلب_رب_ستريبير` | `delocate.libsana.get_rp_stripper` | دالة |
| `ديلوكات_ليبسانا_ديبيندينسي_نوت_فاوند` | `delocate.libsana.DependencyNotFound` | دالة |
| `ديلوكات_ليبسانا_ديلوكاتيون_خطأ` | `delocate.libsana.DelocationError` | دالة |
| `ديلوكات_ليبسانا_ريسولف_ديناميك_باثس` | `delocate.libsana.resolve_dynamic_paths` | دالة |
| `ديلوكات_ليبسانا_ريسولف_رباث` | `delocate.libsana.resolve_rpath` | دالة |
| `ديلوكات_ليبسانا_ستريبيد_ليب_قاموس` | `delocate.libsana.stripped_lib_dict` | دالة |
| `ديلوكات_ليبسانا_سيرتش_ينفيرونمينت_فور_ليب` | `delocate.libsana.search_environment_for_lib` | دالة |
| `ديلوكات_ليبسانا_والك_ديريكتوري` | `delocate.libsana.walk_directory` | دالة |
| `ديلوكات_ليبسانا_والك_ليبراري` | `delocate.libsana.walk_library` | دالة |
| `ديلوكات_ليبسانا_وهيل_ليبس` | `delocate.libsana.wheel_libs` | دالة |
| `ديلوكات_وهيلتولس_أضف_بلاتفورمس` | `delocate.wheeltools.add_platforms` | دالة |
| `ديلوكات_وهيلتولس_ريوريت_ريكورد` | `delocate.wheeltools.rewrite_record` | دالة |
| `ديلوكات_وهيلتولس_وهيل_تولس_خطأ` | `delocate.wheeltools.WheelToolsError` | دالة |
| `ديلوكات_وهيلتولس_ين_وهيل` | `delocate.wheeltools.InWheel` | دالة |
| `ديلوكات_وهيلتولس_ين_وهيل_كتكس` | `delocate.wheeltools.InWheelCtx` | دالة |
| `ديلوكات_ديلوكاتينج_DLC_بريفيكس` | `delocate.delocating.DLC_PREFIX` | ثابت |
| `ديلوكات_ديلوكاتينج_LC_BUILD_فيرسيون` | `delocate.delocating.LC_BUILD_VERSION` | ثابت |
| `ديلوكات_ديلوكاتينج_LC_فيرسيون_MIN_ماكوسكس` | `delocate.delocating.LC_VERSION_MIN_MACOSX` | ثابت |
| `ديلوكات_ديلوكاتينج_PIPE` | `delocate.delocating.PIPE` | ثابت |
