"""مولّد تلقائياً — مكتبة iopath لـ APL.

مكتبة iopath للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية iopath، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IOPATH_FUNCS = {
    "يوباث_تابولار_تابولار_يو_تابولار_مسار_هاندلير": "iopath.tabular.tabular_io.TabularPathHandler",
    "يوباث_تابولار_تابولار_يو_تابولار_وري_بارسير": "iopath.tabular.tabular_io.TabularUriParser",
    "يوباث_تابولار_تابولار_يو_تابولار_وري_بارسير_بارس_وري": "iopath.tabular.tabular_io.TabularUriParser.parse_uri",
    "يوباث_كومون_دونلود_دونلود": "iopath.common.download.download",
    "يوباث_كومون_س_3_S_3_مسار_هاندلير": "iopath.common.s3.S3PathHandler",
    "يوباث_كومون_س_3_S_3_مقطع_اقرأ_IO": "iopath.common.s3.S3ChunkReadIO",
    "يوباث_كومون_س_3_S_3_مقطع_اقرأ_IO_أغلق": "iopath.common.s3.S3ChunkReadIO.close",
    "يوباث_كومون_س_3_S_3_مقطع_اقرأ_IO_ابحث": "iopath.common.s3.S3ChunkReadIO.seek",
    "يوباث_كومون_س_3_S_3_مقطع_اقرأ_IO_اقرأ": "iopath.common.s3.S3ChunkReadIO.read",
    "يوباث_كومون_س_3_S_3_مقطع_اقرأ_IO_اقرأ_1": "iopath.common.s3.S3ChunkReadIO.read1",
    "يوباث_كومون_س_3_S_3_مقطع_اقرأ_IO_اكتب": "iopath.common.s3.S3ChunkReadIO.write",
    "يوباث_كومون_س_3_S_3_مقطع_اقرأ_IO_ترونكات": "iopath.common.s3.S3ChunkReadIO.truncate",
    "يوباث_كومون_س_3_S_3_مقطع_اقرأ_IO_تيل": "iopath.common.s3.S3ChunkReadIO.tell",
    "يوباث_كومون_س_3_S_3_مقطع_اقرأ_IO_ريدابل": "iopath.common.s3.S3ChunkReadIO.readable",
    "يوباث_كومون_س_3_S_3_مقطع_اقرأ_IO_سيكابل": "iopath.common.s3.S3ChunkReadIO.seekable",
    "يوباث_كومون_س_3_S_3_مقطع_اقرأ_IO_فيلينو": "iopath.common.s3.S3ChunkReadIO.fileno",
    "يوباث_كومون_س_3_S_3_مقطع_اقرأ_IO_وريتابل": "iopath.common.s3.S3ChunkReadIO.writable",
    "يوباث_كومون_س_3_س_3_أغلق_اند_وبلود": "iopath.common.s3.s3_close_and_upload",
    "يوباث_كومون_ملف_يو_تابولار_IO": "iopath.common.file_io.TabularIO",
    "يوباث_كومون_ملف_يو_جلب_ذاكرة_مؤقتة_دير": "iopath.common.file_io.get_cache_dir",
    "يوباث_كومون_ملف_يو_كسول_مسار": "iopath.common.file_io.LazyPath",
    "يوباث_كومون_ملف_يو_مسار_ماناجير": "iopath.common.file_io.PathManager",
    "يوباث_كومون_ملف_يو_مسار_ماناجير_اسينك_أغلق": "iopath.common.file_io.PathManager.async_close",
    "يوباث_كومون_ملف_يو_مسار_ماناجير_اسينك_اربط": "iopath.common.file_io.PathManager.async_join",
    "يوباث_كومون_ملف_يو_مسار_ماناجير_افتح": "iopath.common.file_io.PathManager.open",
    "يوباث_كومون_ملف_يو_مسار_ماناجير_انسخ": "iopath.common.file_io.PathManager.copy",
    "يوباث_كومون_ملف_يو_مسار_ماناجير_انسخ_فروم_لوكال": "iopath.common.file_io.PathManager.copy_from_local",
    "يوباث_كومون_ملف_يو_مسار_ماناجير_جلب_لوكال_مسار": "iopath.common.file_io.PathManager.get_local_path",
    "يوباث_كومون_ملف_يو_مسار_ماناجير_رم": "iopath.common.file_io.PathManager.rm",
    "يوباث_كومون_ملف_يو_مسار_ماناجير_ريجيستير_هاندلير": "iopath.common.file_io.PathManager.register_handler",
    "يوباث_كومون_ملف_يو_مسار_ماناجير_سيملينك": "iopath.common.file_io.PathManager.symlink",
    "يوباث_كومون_ملف_يو_مسار_ماناجير_ضبط_تسجيل": "iopath.common.file_io.PathManager.set_logging",
    "يوباث_كومون_ملف_يو_مسار_ماناجير_ضبط_صارم_كوارجس_تشيكينج": "iopath.common.file_io.PathManager.set_strict_kwargs_checking",
    "يوباث_كومون_ملف_يو_مسار_ماناجير_ضبط_كود": "iopath.common.file_io.PathManager.set_cwd",
    "يوباث_كومون_ملف_يو_مسار_ماناجير_فاكتوري": "iopath.common.file_io.PathManagerFactory",
    "يوباث_كومون_ملف_يو_مسار_ماناجير_فاكتوري_احذف": "iopath.common.file_io.PathManagerFactory.remove",
    "يوباث_كومون_ملف_يو_مسار_ماناجير_فاكتوري_جلب": "iopath.common.file_io.PathManagerFactory.get",
    "يوباث_كومون_ملف_يو_مسار_ماناجير_لس": "iopath.common.file_io.PathManager.ls",
    "يوباث_كومون_ملف_يو_مسار_ماناجير_مف": "iopath.common.file_io.PathManager.mv",
    "يوباث_كومون_ملف_يو_مسار_ماناجير_مكديرس": "iopath.common.file_io.PathManager.mkdirs",
    "يوباث_كومون_ملف_يو_مسار_ماناجير_وبينا": "iopath.common.file_io.PathManager.opena",
    "يوباث_كومون_ملف_يو_مسار_ماناجير_وبينت": "iopath.common.file_io.PathManager.opent",
    "يوباث_كومون_ملف_يو_مسار_ماناجير_يسدير": "iopath.common.file_io.PathManager.isdir",
    "يوباث_كومون_ملف_يو_مسار_ماناجير_يسفيل": "iopath.common.file_io.PathManager.isfile",
    "يوباث_كومون_ملف_يو_مسار_ماناجير_يكسيستس": "iopath.common.file_io.PathManager.exists",
    "يوباث_كومون_ملف_يو_مسار_هاندلير": "iopath.common.file_io.PathHandler",
    "يوباث_كومون_ملف_يو_ملف_قفل": "iopath.common.file_io.file_lock",
    "يوباث_كومون_ملف_يو_ناتيف_مسار_هاندلير": "iopath.common.file_io.NativePathHandler",
    "يوباث_كومون_ملف_يو_هتبورل_هاندلير": "iopath.common.file_io.HTTPURLHandler",
    "يوباث_كومون_ملف_يو_واحد_دريف_مسار_هاندلير": "iopath.common.file_io.OneDrivePathHandler",
    "يوباث_كومون_ملف_يو_واحد_دريف_مسار_هاندلير_إنشاء_واحد_دريف_ديريكت_دونلود": "iopath.common.file_io.OneDrivePathHandler.create_one_drive_direct_download",
    "يوباث_كومون_نون_بلوكينج_يو_مسار_بيانات": "iopath.common.non_blocking_io.PathData",
    "يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_IO": "iopath.common.non_blocking_io.NonBlockingIO",
    "يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_IO_أغلق": "iopath.common.non_blocking_io.NonBlockingIO.close",
    "يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_IO_ابحث": "iopath.common.non_blocking_io.NonBlockingIO.seek",
    "يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_IO_اكتب": "iopath.common.non_blocking_io.NonBlockingIO.write",
    "يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_IO_ترونكات": "iopath.common.non_blocking_io.NonBlockingIO.truncate",
    "يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_IO_تيل": "iopath.common.non_blocking_io.NonBlockingIO.tell",
    "يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_IO_ريدابل": "iopath.common.non_blocking_io.NonBlockingIO.readable",
    "يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_IO_سيكابل": "iopath.common.non_blocking_io.NonBlockingIO.seekable",
    "يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_IO_ماناجير": "iopath.common.non_blocking_io.NonBlockingIOManager",
    "يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_IO_ماناجير_جلب_نون_بلوكينج_يو": "iopath.common.non_blocking_io.NonBlockingIOManager.get_non_blocking_io",
    "يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_IO_وريتابل": "iopath.common.non_blocking_io.NonBlockingIO.writable",
    "يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_بوفيريد_IO": "iopath.common.non_blocking_io.NonBlockingBufferedIO",
    "يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_بوفيريد_IO_أغلق": "iopath.common.non_blocking_io.NonBlockingBufferedIO.close",
    "يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_بوفيريد_IO_اكتب": "iopath.common.non_blocking_io.NonBlockingBufferedIO.write",
    "يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_بوفيريد_IO_ريدابل": "iopath.common.non_blocking_io.NonBlockingBufferedIO.readable",
    "يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_بوفيريد_IO_سيكابل": "iopath.common.non_blocking_io.NonBlockingBufferedIO.seekable",
    "يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_بوفيريد_IO_فلوش": "iopath.common.non_blocking_io.NonBlockingBufferedIO.flush",
    "يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_بوفيريد_IO_وريتابل": "iopath.common.non_blocking_io.NonBlockingBufferedIO.writable",
    "يوباث_كومون_يفينت_لوجير_يفينت_لوجير": "iopath.common.event_logger.EventLogger",
    "يوباث_كومون_يفينت_لوجير_يفينت_لوجير_أضف_مفاتيح": "iopath.common.event_logger.EventLogger.add_keys",
    "يوباث_كومون_يفينت_لوجير_يفينت_لوجير_أضف_مفتاح": "iopath.common.event_logger.EventLogger.add_key",
    "يوباث_كومون_يفينت_لوجير_يفينت_لوجير_أضف_وريتير": "iopath.common.event_logger.EventLogger.add_writer",
    "يوباث_كومون_يفينت_لوجير_يفينت_لوجير_سجل_يفينت": "iopath.common.event_logger.EventLogger.log_event",
    "يوباث_كومون_يفينت_لوجير_يفينت_لوجير_ضبط_تسجيل": "iopath.common.event_logger.EventLogger.set_logging",
    "يوباث_كومون_يفينت_لوجير_يفينت_لوجير_هل_تسجيل_ينابليد": "iopath.common.event_logger.EventLogger.is_logging_enabled",
}

IOPATH_CONSTS = {
    "يوباث_كومون_س_3_S_3_مسار_هاندلير_CACHE_سوبدير_NAME": "iopath.common.s3.S3PathHandler.CACHE_SUBDIR_NAME",
    "يوباث_كومون_س_3_S_3_مسار_هاندلير_S3_بريفيكس": "iopath.common.s3.S3PathHandler.S3_PREFIX",
    "يوباث_كومون_س_3_S_3_مقطع_اقرأ_IO_افتراضي_CHUNK_SIZE": "iopath.common.s3.S3ChunkReadIO.DEFAULT_CHUNK_SIZE",
    "يوباث_كومون_ملف_يو_مسار_ماناجير_فاكتوري_جلوبال_PATH_ماناجير": "iopath.common.file_io.PathManagerFactory.GLOBAL_PATH_MANAGER",
    "يوباث_كومون_ملف_يو_هتبورل_هاندلير_MAX_فيلينام_LEN": "iopath.common.file_io.HTTPURLHandler.MAX_FILENAME_LEN",
    "يوباث_كومون_ملف_يو_واحد_دريف_مسار_هاندلير_ONE_DRIVE_بريفيكس": "iopath.common.file_io.OneDrivePathHandler.ONE_DRIVE_PREFIX",
    "يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_بوفيريد_IO_MAX_بوفير_BYTES": "iopath.common.non_blocking_io.NonBlockingBufferedIO.MAX_BUFFER_BYTES",
    "يوباث_كومون_يفينت_لوجير_يفينت_لوجير_OP_KEY": "iopath.common.event_logger.EventLogger.OP_KEY",
    "يوباث_كومون_يفينت_لوجير_يفينت_لوجير_افتراضي_TOPIC": "iopath.common.event_logger.EventLogger.DEFAULT_TOPIC",
    "يوباث_كومون_يفينت_لوجير_يفينت_لوجير_سامبلينج_بيريود": "iopath.common.event_logger.EventLogger.SAMPLING_PERIOD",
}

IMPORT_MODULES = ['iopath', 'iopath.common.download', 'iopath.common.event_logger', 'iopath.common.file_io', 'iopath.common.non_blocking_io', 'iopath.common.s3', 'iopath.tabular.tabular_io']
IMPORT_CHECK = r"(?<![\w.])(?:iopath)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IOPATH_HELP = [
    "# iopath - مكتبة iopath للغة APL",
]

_IOPATH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _iopath_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IOPATH_CONSTS:
        return IOPATH_CONSTS[word]
    if word in IOPATH_FUNCS:
        return IOPATH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IOPATH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IOPATH_TOKEN.sub(_iopath_replace, text)
