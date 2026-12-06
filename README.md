# مكتبة gitman للغة APL

مكتبة gitman للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gitman`.

## التثبيت

```
عمار مكتبة تحميل gitman
```

أو من داخل مشروعك:

```apl
استورد gitman
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gitman`، فلازم تكون متسطبة:

```
pip install gitman
```

## الكلمات اللي بتضيفها

**108 عنصراً عربياً** (الدوال: 80، الثوابت: 28).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جيتمان_بلوجين_مين` | `gitman.plugin.main` | دالة |
| `جيتمان_جيت_إنشاء_برانتش_لوكال` | `gitman.git.create_branch_local` | دالة |
| `جيتمان_جيت_ابلي_سبارس_تشيكاوت` | `gitman.git.apply_sparse_checkout` | دالة |
| `جيتمان_جيت_ام` | `gitman.git.am` | دالة |
| `جيتمان_جيت_تشانجيس` | `gitman.git.changes` | دالة |
| `جيتمان_جيت_تشيكاوت` | `gitman.git.checkout` | دالة |
| `جيتمان_جيت_جلب_برانتش` | `gitman.git.get_branch` | دالة |
| `جيتمان_جيت_جلب_تاج` | `gitman.git.get_tag` | دالة |
| `جيتمان_جيت_جلب_هاش` | `gitman.git.get_hash` | دالة |
| `جيتمان_جيت_جلب_وبجيكت_ريف` | `gitman.git.get_object_rev` | دالة |
| `جيتمان_جيت_جلب_ورل` | `gitman.git.get_url` | دالة |
| `جيتمان_جيت_جيت` | `gitman.git.git` | دالة |
| `جيتمان_جيت_جيتسفن` | `gitman.git.gitsvn` | دالة |
| `جيتمان_جيت_حدّث` | `gitman.git.update` | دالة |
| `جيتمان_جيت_ريبويلد` | `gitman.git.rebuild` | دالة |
| `جيتمان_جيت_سانيتيز_سبارس_باثس` | `gitman.git.sanitize_sparse_paths` | دالة |
| `جيتمان_جيت_فاليد` | `gitman.git.valid` | دالة |
| `جيتمان_جيت_فيتش` | `gitman.git.fetch` | دالة |
| `جيتمان_جيت_كلون` | `gitman.git.clone` | دالة |
| `جيتمان_جيت_هل_شا` | `gitman.git.is_sha` | دالة |
| `جيتمان_جيت_هل_فيتش_ريكويريد` | `gitman.git.is_fetch_required` | دالة |
| `جيتمان_ديكوراتورس_بريسيرف_كود` | `gitman.decorators.preserve_cwd` | دالة |
| `جيتمان_شيل_استدعاء` | `gitman.shell.call` | دالة |
| `جيتمان_شيل_بود` | `gitman.shell.pwd` | دالة |
| `جيتمان_شيل_رم` | `gitman.shell.rm` | دالة |
| `جيتمان_شيل_شو` | `gitman.shell.show` | دالة |
| `جيتمان_شيل_كد` | `gitman.shell.cd` | دالة |
| `جيتمان_شيل_لن` | `gitman.shell.ln` | دالة |
| `جيتمان_شيل_مكدير` | `gitman.shell.mkdir` | دالة |
| `جيتمان_كلي_مين` | `gitman.cli.main` | دالة |
| `جيتمان_كوماندس_احذف` | `gitman.commands.delete` | دالة |
| `جيتمان_كوماندس_حدّث` | `gitman.commands.update` | دالة |
| `جيتمان_كوماندس_ديسبلي` | `gitman.commands.display` | دالة |
| `جيتمان_كوماندس_شو` | `gitman.commands.show` | دالة |
| `جيتمان_كوماندس_قفل` | `gitman.commands.lock` | دالة |
| `جيتمان_كوماندس_يديت` | `gitman.commands.edit` | دالة |
| `جيتمان_كوماندس_ينستال` | `gitman.commands.install` | دالة |
| `جيتمان_كوماندس_ينيت` | `gitman.commands.init` | دالة |
| `جيتمان_كومون_برومبت` | `gitman.common.prompt` | دالة |
| `جيتمان_كومون_بوسيتيف_صحيح` | `gitman.common.positive_int` | دالة |
| `جيتمان_كومون_ديدينت` | `gitman.common.dedent` | دالة |
| `جيتمان_كومون_ستيل` | `gitman.common.style` | دالة |
| `جيتمان_كومون_شو` | `gitman.common.show` | دالة |
| `جيتمان_كومون_كونفيجور_تسجيل` | `gitman.common.configure_logging` | دالة |
| `جيتمان_كومون_نيولين` | `gitman.common.newline` | دالة |
| `جيتمان_كومون_وارنينج_فورماتير` | `gitman.common.WarningFormatter` | دالة |
| `جيتمان_كومون_وارنينج_فورماتير_فورمات` | `gitman.common.WarningFormatter.format` | دالة |
| `جيتمان_كومون_ويد_هيلب_فورماتير` | `gitman.common.WideHelpFormatter` | دالة |
| `جيتمان_كومون_يندينت` | `gitman.common.indent` | دالة |
| `جيتمان_موديلس_إعداد_إعداد` | `gitman.models.config.Config` | دالة |
| `جيتمان_موديلس_إعداد_إعداد_ابلي_باتشيس` | `gitman.models.config.Config.apply_patches` | دالة |
| `جيتمان_موديلس_إعداد_إعداد_جلب_توب_ليفيل_ديبيندينسيس` | `gitman.models.config.Config.get_top_level_dependencies` | دالة |
| `جيتمان_موديلس_إعداد_إعداد_جلب_ديبيندينسيس` | `gitman.models.config.Config.get_dependencies` | دالة |
| `جيتمان_موديلس_إعداد_إعداد_جلب_مسار` | `gitman.models.config.Config.get_path` | دالة |
| `جيتمان_موديلس_إعداد_إعداد_سجل` | `gitman.models.config.Config.log` | دالة |
| `جيتمان_موديلس_إعداد_إعداد_شغّل_سكريبتس` | `gitman.models.config.Config.run_scripts` | دالة |
| `جيتمان_موديلس_إعداد_إعداد_فاليدات` | `gitman.models.config.Config.validate` | دالة |
| `جيتمان_موديلس_إعداد_إعداد_قفل_ديبيندينسيس` | `gitman.models.config.Config.lock_dependencies` | دالة |
| `جيتمان_موديلس_إعداد_إعداد_كلين_ديبيندينسيس` | `gitman.models.config.Config.clean_dependencies` | دالة |
| `جيتمان_موديلس_إعداد_إعداد_ونينستال_ديبيندينسيس` | `gitman.models.config.Config.uninstall_dependencies` | دالة |
| `جيتمان_موديلس_إعداد_إعداد_ينستال_ديبيندينسيس` | `gitman.models.config.Config.install_dependencies` | دالة |
| `جيتمان_موديلس_إعداد_جد_نيستيد_كونفيجس` | `gitman.models.config.find_nested_configs` | دالة |
| `جيتمان_موديلس_إعداد_حمّل_إعداد` | `gitman.models.config.load_config` | دالة |
| `جيتمان_موديلس_جمّع_جمّع` | `gitman.models.group.Group` | دالة |
| `جيتمان_موديلس_ساورك_إنشاء_سيم_لينك` | `gitman.models.source.create_sym_link` | دالة |
| `جيتمان_موديلس_ساورك_ساورك` | `gitman.models.source.Source` | دالة |
| `جيتمان_موديلس_ساورك_ساورك_إنشاء_لينكس` | `gitman.models.source.Source.create_links` | دالة |
| `جيتمان_موديلس_ساورك_ساورك_ابلي_باتشيس` | `gitman.models.source.Source.apply_patches` | دالة |
| `جيتمان_موديلس_ساورك_ساورك_حدّث_فيليس` | `gitman.models.source.Source.update_files` | دالة |
| `جيتمان_موديلس_ساورك_ساورك_شغّل_سكريبتس` | `gitman.models.source.Source.run_scripts` | دالة |
| `جيتمان_موديلس_ساورك_ساورك_قفل` | `gitman.models.source.Source.lock` | دالة |
| `جيتمان_موديلس_ساورك_ساورك_يدينتيفي` | `gitman.models.source.Source.identify` | دالة |
| `جيتمان_موديلس_ساورك_لينك` | `gitman.models.source.Link` | دالة |
| `جيتمان_موديلس_ساورك_يدينتيتي` | `gitman.models.source.Identity` | دالة |
| `جيتمان_يكسيبتيونس_باتش_فيلور` | `gitman.exceptions.PatchFailure` | دالة |
| `جيتمان_يكسيبتيونس_سكريبت_فيلور` | `gitman.exceptions.ScriptFailure` | دالة |
| `جيتمان_يكسيبتيونس_شيل_خطأ` | `gitman.exceptions.ShellError` | دالة |
| `جيتمان_يكسيبتيونس_ونكوميتيد_تشانجيس` | `gitman.exceptions.UncommittedChanges` | دالة |
| `جيتمان_يكسيبتيونس_ينفاليد_إعداد` | `gitman.exceptions.InvalidConfig` | دالة |
| `جيتمان_يكسيبتيونس_ينفاليد_ريبوسيتوري` | `gitman.exceptions.InvalidRepository` | دالة |
| `جيتمان_بلوجين_PROG` | `gitman.plugin.PROG` | ثابت |
| `جيتمان_بلوجين_ديسكريبتيون` | `gitman.plugin.DESCRIPTION` | ثابت |
| `جيتمان_سيتينجس_CACHE` | `gitman.settings.CACHE` | ثابت |
| `جيتمان_سيتينجس_CACHE_ديسابل` | `gitman.settings.CACHE_DISABLE` | ثابت |
| `جيتمان_سيتينجس_CI` | `gitman.settings.CI` | ثابت |
| `جيتمان_سيتينجس_QUIET_تسجيل_LEVEL` | `gitman.settings.QUIET_LOGGING_LEVEL` | ثابت |
| `جيتمان_سيتينجس_افتراضي_تسجيل_LEVEL` | `gitman.settings.DEFAULT_LOGGING_LEVEL` | ثابت |
| `جيتمان_سيتينجس_افتراضي_تسجيل_فورمات` | `gitman.settings.DEFAULT_LOGGING_FORMAT` | ثابت |
| `جيتمان_سيتينجس_تسجيل_داتيفمت` | `gitman.settings.LOGGING_DATEFMT` | ثابت |
| `جيتمان_سيتينجس_ريكوردينج_DELAY` | `gitman.settings.RECORDING_DELAY` | ثابت |
| `جيتمان_سيتينجس_فيربوس_تسجيل_LEVEL` | `gitman.settings.VERBOSE_LOGGING_LEVEL` | ثابت |
| `جيتمان_سيتينجس_فيربوس_تسجيل_فورمات` | `gitman.settings.VERBOSE_LOGGING_FORMAT` | ثابت |
| `جيتمان_سيتينجس_فيربوسي2_تسجيل_LEVEL` | `gitman.settings.VERBOSE2_LOGGING_LEVEL` | ثابت |
| `جيتمان_سيتينجس_فيربوسي2_تسجيل_فورمات` | `gitman.settings.VERBOSE2_LOGGING_FORMAT` | ثابت |
| `جيتمان_سيتينجس_ليفيليد_تسجيل_فورمات` | `gitman.settings.LEVELED_LOGGING_FORMAT` | ثابت |
| `جيتمان_شيل_CMD_بريفيكس` | `gitman.shell.CMD_PREFIX` | ثابت |
| `جيتمان_شيل_OUT_بريفيكس` | `gitman.shell.OUT_PREFIX` | ثابت |
| `جيتمان_كومون_BLUE` | `gitman.common.BLUE` | ثابت |
| `جيتمان_كومون_BOLD` | `gitman.common.BOLD` | ثابت |
| `جيتمان_كومون_CYAN` | `gitman.common.CYAN` | ثابت |
| `جيتمان_كومون_GREEN` | `gitman.common.GREEN` | ثابت |
| `جيتمان_كومون_RED` | `gitman.common.RED` | ثابت |
| `جيتمان_كومون_RESET` | `gitman.common.RESET` | ثابت |
| `جيتمان_كومون_WHITE` | `gitman.common.WHITE` | ثابت |
| `جيتمان_كومون_ماجينتا` | `gitman.common.MAGENTA` | ثابت |
| `جيتمان_كومون_يلو` | `gitman.common.YELLOW` | ثابت |
| `جيتمان_موديلس_ساورك_ساورك_DIRTY` | `gitman.models.source.Source.DIRTY` | ثابت |
| `جيتمان_موديلس_ساورك_ساورك_ونكنون` | `gitman.models.source.Source.UNKNOWN` | ثابت |
