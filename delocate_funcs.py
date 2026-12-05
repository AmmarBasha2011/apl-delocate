"""مولّد تلقائياً — مكتبة delocate لـ APL.

مكتبة delocate للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية delocate، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DELOCATE_FUNCS = {
    "ديلوكات_بكجينفو_اقرأ_بكج_معلومات": "delocate.pkginfo.read_pkg_info",
    "ديلوكات_بكجينفو_اقرأ_بكج_معلومات_بايتات": "delocate.pkginfo.read_pkg_info_bytes",
    "ديلوكات_بكجينفو_اكتب_بكج_معلومات": "delocate.pkginfo.write_pkg_info",
    "ديلوكات_تمبديرس_تيمبوراري_ديريكتوري": "delocate.tmpdirs.TemporaryDirectory",
    "ديلوكات_تمبديرس_تيمبوراري_ديريكتوري_كلينوب": "delocate.tmpdirs.TemporaryDirectory.cleanup",
    "ديلوكات_تمبديرس_ين_تيمبوراري_ديريكتوري": "delocate.tmpdirs.InTemporaryDirectory",
    "ديلوكات_تمبديرس_ين_جيفين_ديريكتوري": "delocate.tmpdirs.InGivenDirectory",
    "ديلوكات_تولس_اضمم_2_دير": "delocate.tools.zip2dir",
    "ديلوكات_تولس_بارس_ينستال_اسم": "delocate.tools.parse_install_name",
    "ديلوكات_تولس_باك_تيك": "delocate.tools.back_tick",
    "ديلوكات_تولس_تشمود_بيرمس": "delocate.tools.chmod_perms",
    "ديلوكات_تولس_جد_باكاج_ديرس": "delocate.tools.find_package_dirs",
    "ديلوكات_تولس_جلب_ارتشس": "delocate.tools.get_archs",
    "ديلوكات_تولس_جلب_رباثس": "delocate.tools.get_rpaths",
    "ديلوكات_تولس_جلب_ينستال_ناميس": "delocate.tools.get_install_names",
    "ديلوكات_تولس_جلب_ينستال_يد": "delocate.tools.get_install_id",
    "ديلوكات_تولس_جلب_ينفيرونمينت_فاريابل_باثس": "delocate.tools.get_environment_variable_paths",
    "ديلوكات_تولس_دير_2_اضمم": "delocate.tools.dir2zip",
    "ديلوكات_تولس_فاليدات_سيجناتور": "delocate.tools.validate_signature",
    "ديلوكات_تولس_فريد_حسب_فهرس": "delocate.tools.unique_by_index",
    "ديلوكات_تولس_كمب_كونتينتس": "delocate.tools.cmp_contents",
    "ديلوكات_تولس_ليبو_فوس": "delocate.tools.lipo_fuse",
    "ديلوكات_تولس_ينستال_اسم_خطأ": "delocate.tools.InstallNameError",
    "ديلوكات_تولس_ينسور_بيرميسيونس": "delocate.tools.ensure_permissions",
    "ديلوكات_ديلوكاتينج_انسخ_ريكورس": "delocate.delocating.copy_recurse",
    "ديلوكات_ديلوكاتينج_باتش_وهيل": "delocate.delocating.patch_wheel",
    "ديلوكات_ديلوكاتينج_بادس_ريبورت": "delocate.delocating.bads_report",
    "ديلوكات_ديلوكاتينج_تشيك_ارتشس": "delocate.delocating.check_archs",
    "ديلوكات_ديلوكاتينج_ديلوكات_تري_ليبس": "delocate.delocating.delocate_tree_libs",
    "ديلوكات_ديلوكاتينج_ديلوكات_مسار": "delocate.delocating.delocate_path",
    "ديلوكات_ديلوكاتينج_ديلوكات_وهيل": "delocate.delocating.delocate_wheel",
    "ديلوكات_ديلوكاتينج_صفّي_سيستيم_ليبس": "delocate.delocating.filter_system_libs",
    "ديلوكات_فوس_فوس_تريس": "delocate.fuse.fuse_trees",
    "ديلوكات_فوس_فوس_وهيلس": "delocate.fuse.fuse_wheels",
    "ديلوكات_كمد_ديلوكات_ادبلات_مين": "delocate.cmd.delocate_addplat.main",
    "ديلوكات_كمد_ديلوكات_باتش_مين": "delocate.cmd.delocate_patch.main",
    "ديلوكات_كمد_ديلوكات_فوس_مين": "delocate.cmd.delocate_fuse.main",
    "ديلوكات_كمد_ديلوكات_ليستديبس_مين": "delocate.cmd.delocate_listdeps.main",
    "ديلوكات_كمد_ديلوكات_مسار_مين": "delocate.cmd.delocate_path.main",
    "ديلوكات_كمد_ديلوكات_ميرج_مين": "delocate.cmd.delocate_merge.main",
    "ديلوكات_كمد_ديلوكات_وهيل_مين": "delocate.cmd.delocate_wheel.main",
    "ديلوكات_كمد_كومون_جلوب_باثس": "delocate.cmd.common.glob_paths",
    "ديلوكات_كمد_كومون_ديلوكات_ارجس": "delocate.cmd.common.DelocateArgs",
    "ديلوكات_كمد_كومون_ديلوكات_قيم": "delocate.cmd.common.delocate_values",
    "ديلوكات_كمد_كومون_فيربوسيتي_إعداد": "delocate.cmd.common.verbosity_config",
    "ديلوكات_ليبسانا_تري_ليبس": "delocate.libsana.tree_libs",
    "ديلوكات_ليبسانا_تري_ليبس_فروم_ديريكتوري": "delocate.libsana.tree_libs_from_directory",
    "ديلوكات_ليبسانا_جلب_بريفيكس_ستريبير": "delocate.libsana.get_prefix_stripper",
    "ديلوكات_ليبسانا_جلب_ديبيندينسيس": "delocate.libsana.get_dependencies",
    "ديلوكات_ليبسانا_جلب_رب_ستريبير": "delocate.libsana.get_rp_stripper",
    "ديلوكات_ليبسانا_ديبيندينسي_نوت_فاوند": "delocate.libsana.DependencyNotFound",
    "ديلوكات_ليبسانا_ديلوكاتيون_خطأ": "delocate.libsana.DelocationError",
    "ديلوكات_ليبسانا_ريسولف_ديناميك_باثس": "delocate.libsana.resolve_dynamic_paths",
    "ديلوكات_ليبسانا_ريسولف_رباث": "delocate.libsana.resolve_rpath",
    "ديلوكات_ليبسانا_ستريبيد_ليب_قاموس": "delocate.libsana.stripped_lib_dict",
    "ديلوكات_ليبسانا_سيرتش_ينفيرونمينت_فور_ليب": "delocate.libsana.search_environment_for_lib",
    "ديلوكات_ليبسانا_والك_ديريكتوري": "delocate.libsana.walk_directory",
    "ديلوكات_ليبسانا_والك_ليبراري": "delocate.libsana.walk_library",
    "ديلوكات_ليبسانا_وهيل_ليبس": "delocate.libsana.wheel_libs",
    "ديلوكات_وهيلتولس_أضف_بلاتفورمس": "delocate.wheeltools.add_platforms",
    "ديلوكات_وهيلتولس_ريوريت_ريكورد": "delocate.wheeltools.rewrite_record",
    "ديلوكات_وهيلتولس_وهيل_تولس_خطأ": "delocate.wheeltools.WheelToolsError",
    "ديلوكات_وهيلتولس_ين_وهيل": "delocate.wheeltools.InWheel",
    "ديلوكات_وهيلتولس_ين_وهيل_كتكس": "delocate.wheeltools.InWheelCtx",
}

DELOCATE_CONSTS = {
    "ديلوكات_ديلوكاتينج_DLC_بريفيكس": "delocate.delocating.DLC_PREFIX",
    "ديلوكات_ديلوكاتينج_LC_BUILD_فيرسيون": "delocate.delocating.LC_BUILD_VERSION",
    "ديلوكات_ديلوكاتينج_LC_فيرسيون_MIN_ماكوسكس": "delocate.delocating.LC_VERSION_MIN_MACOSX",
    "ديلوكات_ديلوكاتينج_PIPE": "delocate.delocating.PIPE",
}

IMPORT_MODULES = ['delocate', 'delocate.cmd.common', 'delocate.cmd.delocate_addplat', 'delocate.cmd.delocate_fuse', 'delocate.cmd.delocate_listdeps', 'delocate.cmd.delocate_merge', 'delocate.cmd.delocate_patch', 'delocate.cmd.delocate_path', 'delocate.cmd.delocate_wheel', 'delocate.delocating', 'delocate.fuse', 'delocate.libsana', 'delocate.pkginfo', 'delocate.tmpdirs', 'delocate.tools', 'delocate.wheeltools']
IMPORT_CHECK = r"(?<![\w.])(?:delocate)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DELOCATE_HELP = [
    "# delocate - مكتبة delocate للغة APL",
]

_DELOCATE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _delocate_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DELOCATE_CONSTS:
        return DELOCATE_CONSTS[word]
    if word in DELOCATE_FUNCS:
        return DELOCATE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DELOCATE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DELOCATE_TOKEN.sub(_delocate_replace, text)
