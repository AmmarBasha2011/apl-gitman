"""مولّد تلقائياً — مكتبة gitman لـ APL.

مكتبة gitman للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gitman، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GITMAN_FUNCS = {
    "جيتمان_بلوجين_مين": "gitman.plugin.main",
    "جيتمان_جيت_إنشاء_برانتش_لوكال": "gitman.git.create_branch_local",
    "جيتمان_جيت_ابلي_سبارس_تشيكاوت": "gitman.git.apply_sparse_checkout",
    "جيتمان_جيت_ام": "gitman.git.am",
    "جيتمان_جيت_تشانجيس": "gitman.git.changes",
    "جيتمان_جيت_تشيكاوت": "gitman.git.checkout",
    "جيتمان_جيت_جلب_برانتش": "gitman.git.get_branch",
    "جيتمان_جيت_جلب_تاج": "gitman.git.get_tag",
    "جيتمان_جيت_جلب_هاش": "gitman.git.get_hash",
    "جيتمان_جيت_جلب_وبجيكت_ريف": "gitman.git.get_object_rev",
    "جيتمان_جيت_جلب_ورل": "gitman.git.get_url",
    "جيتمان_جيت_جيت": "gitman.git.git",
    "جيتمان_جيت_جيتسفن": "gitman.git.gitsvn",
    "جيتمان_جيت_حدّث": "gitman.git.update",
    "جيتمان_جيت_ريبويلد": "gitman.git.rebuild",
    "جيتمان_جيت_سانيتيز_سبارس_باثس": "gitman.git.sanitize_sparse_paths",
    "جيتمان_جيت_فاليد": "gitman.git.valid",
    "جيتمان_جيت_فيتش": "gitman.git.fetch",
    "جيتمان_جيت_كلون": "gitman.git.clone",
    "جيتمان_جيت_هل_شا": "gitman.git.is_sha",
    "جيتمان_جيت_هل_فيتش_ريكويريد": "gitman.git.is_fetch_required",
    "جيتمان_ديكوراتورس_بريسيرف_كود": "gitman.decorators.preserve_cwd",
    "جيتمان_شيل_استدعاء": "gitman.shell.call",
    "جيتمان_شيل_بود": "gitman.shell.pwd",
    "جيتمان_شيل_رم": "gitman.shell.rm",
    "جيتمان_شيل_شو": "gitman.shell.show",
    "جيتمان_شيل_كد": "gitman.shell.cd",
    "جيتمان_شيل_لن": "gitman.shell.ln",
    "جيتمان_شيل_مكدير": "gitman.shell.mkdir",
    "جيتمان_كلي_مين": "gitman.cli.main",
    "جيتمان_كوماندس_احذف": "gitman.commands.delete",
    "جيتمان_كوماندس_حدّث": "gitman.commands.update",
    "جيتمان_كوماندس_ديسبلي": "gitman.commands.display",
    "جيتمان_كوماندس_شو": "gitman.commands.show",
    "جيتمان_كوماندس_قفل": "gitman.commands.lock",
    "جيتمان_كوماندس_يديت": "gitman.commands.edit",
    "جيتمان_كوماندس_ينستال": "gitman.commands.install",
    "جيتمان_كوماندس_ينيت": "gitman.commands.init",
    "جيتمان_كومون_برومبت": "gitman.common.prompt",
    "جيتمان_كومون_بوسيتيف_صحيح": "gitman.common.positive_int",
    "جيتمان_كومون_ديدينت": "gitman.common.dedent",
    "جيتمان_كومون_ستيل": "gitman.common.style",
    "جيتمان_كومون_شو": "gitman.common.show",
    "جيتمان_كومون_كونفيجور_تسجيل": "gitman.common.configure_logging",
    "جيتمان_كومون_نيولين": "gitman.common.newline",
    "جيتمان_كومون_وارنينج_فورماتير": "gitman.common.WarningFormatter",
    "جيتمان_كومون_وارنينج_فورماتير_فورمات": "gitman.common.WarningFormatter.format",
    "جيتمان_كومون_ويد_هيلب_فورماتير": "gitman.common.WideHelpFormatter",
    "جيتمان_كومون_يندينت": "gitman.common.indent",
    "جيتمان_موديلس_إعداد_إعداد": "gitman.models.config.Config",
    "جيتمان_موديلس_إعداد_إعداد_ابلي_باتشيس": "gitman.models.config.Config.apply_patches",
    "جيتمان_موديلس_إعداد_إعداد_جلب_توب_ليفيل_ديبيندينسيس": "gitman.models.config.Config.get_top_level_dependencies",
    "جيتمان_موديلس_إعداد_إعداد_جلب_ديبيندينسيس": "gitman.models.config.Config.get_dependencies",
    "جيتمان_موديلس_إعداد_إعداد_جلب_مسار": "gitman.models.config.Config.get_path",
    "جيتمان_موديلس_إعداد_إعداد_سجل": "gitman.models.config.Config.log",
    "جيتمان_موديلس_إعداد_إعداد_شغّل_سكريبتس": "gitman.models.config.Config.run_scripts",
    "جيتمان_موديلس_إعداد_إعداد_فاليدات": "gitman.models.config.Config.validate",
    "جيتمان_موديلس_إعداد_إعداد_قفل_ديبيندينسيس": "gitman.models.config.Config.lock_dependencies",
    "جيتمان_موديلس_إعداد_إعداد_كلين_ديبيندينسيس": "gitman.models.config.Config.clean_dependencies",
    "جيتمان_موديلس_إعداد_إعداد_ونينستال_ديبيندينسيس": "gitman.models.config.Config.uninstall_dependencies",
    "جيتمان_موديلس_إعداد_إعداد_ينستال_ديبيندينسيس": "gitman.models.config.Config.install_dependencies",
    "جيتمان_موديلس_إعداد_جد_نيستيد_كونفيجس": "gitman.models.config.find_nested_configs",
    "جيتمان_موديلس_إعداد_حمّل_إعداد": "gitman.models.config.load_config",
    "جيتمان_موديلس_جمّع_جمّع": "gitman.models.group.Group",
    "جيتمان_موديلس_ساورك_إنشاء_سيم_لينك": "gitman.models.source.create_sym_link",
    "جيتمان_موديلس_ساورك_ساورك": "gitman.models.source.Source",
    "جيتمان_موديلس_ساورك_ساورك_إنشاء_لينكس": "gitman.models.source.Source.create_links",
    "جيتمان_موديلس_ساورك_ساورك_ابلي_باتشيس": "gitman.models.source.Source.apply_patches",
    "جيتمان_موديلس_ساورك_ساورك_حدّث_فيليس": "gitman.models.source.Source.update_files",
    "جيتمان_موديلس_ساورك_ساورك_شغّل_سكريبتس": "gitman.models.source.Source.run_scripts",
    "جيتمان_موديلس_ساورك_ساورك_قفل": "gitman.models.source.Source.lock",
    "جيتمان_موديلس_ساورك_ساورك_يدينتيفي": "gitman.models.source.Source.identify",
    "جيتمان_موديلس_ساورك_لينك": "gitman.models.source.Link",
    "جيتمان_موديلس_ساورك_يدينتيتي": "gitman.models.source.Identity",
    "جيتمان_يكسيبتيونس_باتش_فيلور": "gitman.exceptions.PatchFailure",
    "جيتمان_يكسيبتيونس_سكريبت_فيلور": "gitman.exceptions.ScriptFailure",
    "جيتمان_يكسيبتيونس_شيل_خطأ": "gitman.exceptions.ShellError",
    "جيتمان_يكسيبتيونس_ونكوميتيد_تشانجيس": "gitman.exceptions.UncommittedChanges",
    "جيتمان_يكسيبتيونس_ينفاليد_إعداد": "gitman.exceptions.InvalidConfig",
    "جيتمان_يكسيبتيونس_ينفاليد_ريبوسيتوري": "gitman.exceptions.InvalidRepository",
}

GITMAN_CONSTS = {
    "جيتمان_بلوجين_PROG": "gitman.plugin.PROG",
    "جيتمان_بلوجين_ديسكريبتيون": "gitman.plugin.DESCRIPTION",
    "جيتمان_سيتينجس_CACHE": "gitman.settings.CACHE",
    "جيتمان_سيتينجس_CACHE_ديسابل": "gitman.settings.CACHE_DISABLE",
    "جيتمان_سيتينجس_CI": "gitman.settings.CI",
    "جيتمان_سيتينجس_QUIET_تسجيل_LEVEL": "gitman.settings.QUIET_LOGGING_LEVEL",
    "جيتمان_سيتينجس_افتراضي_تسجيل_LEVEL": "gitman.settings.DEFAULT_LOGGING_LEVEL",
    "جيتمان_سيتينجس_افتراضي_تسجيل_فورمات": "gitman.settings.DEFAULT_LOGGING_FORMAT",
    "جيتمان_سيتينجس_تسجيل_داتيفمت": "gitman.settings.LOGGING_DATEFMT",
    "جيتمان_سيتينجس_ريكوردينج_DELAY": "gitman.settings.RECORDING_DELAY",
    "جيتمان_سيتينجس_فيربوس_تسجيل_LEVEL": "gitman.settings.VERBOSE_LOGGING_LEVEL",
    "جيتمان_سيتينجس_فيربوس_تسجيل_فورمات": "gitman.settings.VERBOSE_LOGGING_FORMAT",
    "جيتمان_سيتينجس_فيربوسي2_تسجيل_LEVEL": "gitman.settings.VERBOSE2_LOGGING_LEVEL",
    "جيتمان_سيتينجس_فيربوسي2_تسجيل_فورمات": "gitman.settings.VERBOSE2_LOGGING_FORMAT",
    "جيتمان_سيتينجس_ليفيليد_تسجيل_فورمات": "gitman.settings.LEVELED_LOGGING_FORMAT",
    "جيتمان_شيل_CMD_بريفيكس": "gitman.shell.CMD_PREFIX",
    "جيتمان_شيل_OUT_بريفيكس": "gitman.shell.OUT_PREFIX",
    "جيتمان_كومون_BLUE": "gitman.common.BLUE",
    "جيتمان_كومون_BOLD": "gitman.common.BOLD",
    "جيتمان_كومون_CYAN": "gitman.common.CYAN",
    "جيتمان_كومون_GREEN": "gitman.common.GREEN",
    "جيتمان_كومون_RED": "gitman.common.RED",
    "جيتمان_كومون_RESET": "gitman.common.RESET",
    "جيتمان_كومون_WHITE": "gitman.common.WHITE",
    "جيتمان_كومون_ماجينتا": "gitman.common.MAGENTA",
    "جيتمان_كومون_يلو": "gitman.common.YELLOW",
    "جيتمان_موديلس_ساورك_ساورك_DIRTY": "gitman.models.source.Source.DIRTY",
    "جيتمان_موديلس_ساورك_ساورك_ونكنون": "gitman.models.source.Source.UNKNOWN",
}

IMPORT_MODULES = ['gitman', 'gitman.cli', 'gitman.commands', 'gitman.common', 'gitman.decorators', 'gitman.exceptions', 'gitman.git', 'gitman.models.config', 'gitman.models.group', 'gitman.models.source', 'gitman.plugin', 'gitman.settings', 'gitman.shell']
IMPORT_CHECK = r"(?<![\w.])(?:gitman)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GITMAN_HELP = [
    "# gitman - مكتبة gitman للغة APL",
]

_GITMAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gitman_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GITMAN_CONSTS:
        return GITMAN_CONSTS[word]
    if word in GITMAN_FUNCS:
        return GITMAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GITMAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GITMAN_TOKEN.sub(_gitman_replace, text)
