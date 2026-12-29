Last updated: 2026-12-04

# مكتبة iopath للغة APL

مكتبة iopath للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `iopath`.

## التثبيت

```
عمار مكتبة تحميل iopath
```

أو من داخل مشروعك:

```apl
استورد iopath
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `iopath`، فلازم تكون متسطبة:

```
pip install iopath
```

## الكلمات اللي بتضيفها

**87 عنصراً عربياً** (الدوال: 77، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يوباث_تابولار_تابولار_يو_تابولار_مسار_هاندلير` | `iopath.tabular.tabular_io.TabularPathHandler` | دالة |
| `يوباث_تابولار_تابولار_يو_تابولار_وري_بارسير` | `iopath.tabular.tabular_io.TabularUriParser` | دالة |
| `يوباث_تابولار_تابولار_يو_تابولار_وري_بارسير_بارس_وري` | `iopath.tabular.tabular_io.TabularUriParser.parse_uri` | دالة |
| `يوباث_كومون_دونلود_دونلود` | `iopath.common.download.download` | دالة |
| `يوباث_كومون_س_3_S_3_مسار_هاندلير` | `iopath.common.s3.S3PathHandler` | دالة |
| `يوباث_كومون_س_3_S_3_مقطع_اقرأ_IO` | `iopath.common.s3.S3ChunkReadIO` | دالة |
| `يوباث_كومون_س_3_S_3_مقطع_اقرأ_IO_أغلق` | `iopath.common.s3.S3ChunkReadIO.close` | دالة |
| `يوباث_كومون_س_3_S_3_مقطع_اقرأ_IO_ابحث` | `iopath.common.s3.S3ChunkReadIO.seek` | دالة |
| `يوباث_كومون_س_3_S_3_مقطع_اقرأ_IO_اقرأ` | `iopath.common.s3.S3ChunkReadIO.read` | دالة |
| `يوباث_كومون_س_3_S_3_مقطع_اقرأ_IO_اقرأ_1` | `iopath.common.s3.S3ChunkReadIO.read1` | دالة |
| `يوباث_كومون_س_3_S_3_مقطع_اقرأ_IO_اكتب` | `iopath.common.s3.S3ChunkReadIO.write` | دالة |
| `يوباث_كومون_س_3_S_3_مقطع_اقرأ_IO_ترونكات` | `iopath.common.s3.S3ChunkReadIO.truncate` | دالة |
| `يوباث_كومون_س_3_S_3_مقطع_اقرأ_IO_تيل` | `iopath.common.s3.S3ChunkReadIO.tell` | دالة |
| `يوباث_كومون_س_3_S_3_مقطع_اقرأ_IO_ريدابل` | `iopath.common.s3.S3ChunkReadIO.readable` | دالة |
| `يوباث_كومون_س_3_S_3_مقطع_اقرأ_IO_سيكابل` | `iopath.common.s3.S3ChunkReadIO.seekable` | دالة |
| `يوباث_كومون_س_3_S_3_مقطع_اقرأ_IO_فيلينو` | `iopath.common.s3.S3ChunkReadIO.fileno` | دالة |
| `يوباث_كومون_س_3_S_3_مقطع_اقرأ_IO_وريتابل` | `iopath.common.s3.S3ChunkReadIO.writable` | دالة |
| `يوباث_كومون_س_3_س_3_أغلق_اند_وبلود` | `iopath.common.s3.s3_close_and_upload` | دالة |
| `يوباث_كومون_ملف_يو_تابولار_IO` | `iopath.common.file_io.TabularIO` | دالة |
| `يوباث_كومون_ملف_يو_جلب_ذاكرة_مؤقتة_دير` | `iopath.common.file_io.get_cache_dir` | دالة |
| `يوباث_كومون_ملف_يو_كسول_مسار` | `iopath.common.file_io.LazyPath` | دالة |
| `يوباث_كومون_ملف_يو_مسار_ماناجير` | `iopath.common.file_io.PathManager` | دالة |
| `يوباث_كومون_ملف_يو_مسار_ماناجير_اسينك_أغلق` | `iopath.common.file_io.PathManager.async_close` | دالة |
| `يوباث_كومون_ملف_يو_مسار_ماناجير_اسينك_اربط` | `iopath.common.file_io.PathManager.async_join` | دالة |
| `يوباث_كومون_ملف_يو_مسار_ماناجير_افتح` | `iopath.common.file_io.PathManager.open` | دالة |
| `يوباث_كومون_ملف_يو_مسار_ماناجير_انسخ` | `iopath.common.file_io.PathManager.copy` | دالة |
| `يوباث_كومون_ملف_يو_مسار_ماناجير_انسخ_فروم_لوكال` | `iopath.common.file_io.PathManager.copy_from_local` | دالة |
| `يوباث_كومون_ملف_يو_مسار_ماناجير_جلب_لوكال_مسار` | `iopath.common.file_io.PathManager.get_local_path` | دالة |
| `يوباث_كومون_ملف_يو_مسار_ماناجير_رم` | `iopath.common.file_io.PathManager.rm` | دالة |
| `يوباث_كومون_ملف_يو_مسار_ماناجير_ريجيستير_هاندلير` | `iopath.common.file_io.PathManager.register_handler` | دالة |
| `يوباث_كومون_ملف_يو_مسار_ماناجير_سيملينك` | `iopath.common.file_io.PathManager.symlink` | دالة |
| `يوباث_كومون_ملف_يو_مسار_ماناجير_ضبط_تسجيل` | `iopath.common.file_io.PathManager.set_logging` | دالة |
| `يوباث_كومون_ملف_يو_مسار_ماناجير_ضبط_صارم_كوارجس_تشيكينج` | `iopath.common.file_io.PathManager.set_strict_kwargs_checking` | دالة |
| `يوباث_كومون_ملف_يو_مسار_ماناجير_ضبط_كود` | `iopath.common.file_io.PathManager.set_cwd` | دالة |
| `يوباث_كومون_ملف_يو_مسار_ماناجير_فاكتوري` | `iopath.common.file_io.PathManagerFactory` | دالة |
| `يوباث_كومون_ملف_يو_مسار_ماناجير_فاكتوري_احذف` | `iopath.common.file_io.PathManagerFactory.remove` | دالة |
| `يوباث_كومون_ملف_يو_مسار_ماناجير_فاكتوري_جلب` | `iopath.common.file_io.PathManagerFactory.get` | دالة |
| `يوباث_كومون_ملف_يو_مسار_ماناجير_لس` | `iopath.common.file_io.PathManager.ls` | دالة |
| `يوباث_كومون_ملف_يو_مسار_ماناجير_مف` | `iopath.common.file_io.PathManager.mv` | دالة |
| `يوباث_كومون_ملف_يو_مسار_ماناجير_مكديرس` | `iopath.common.file_io.PathManager.mkdirs` | دالة |
| `يوباث_كومون_ملف_يو_مسار_ماناجير_وبينا` | `iopath.common.file_io.PathManager.opena` | دالة |
| `يوباث_كومون_ملف_يو_مسار_ماناجير_وبينت` | `iopath.common.file_io.PathManager.opent` | دالة |
| `يوباث_كومون_ملف_يو_مسار_ماناجير_يسدير` | `iopath.common.file_io.PathManager.isdir` | دالة |
| `يوباث_كومون_ملف_يو_مسار_ماناجير_يسفيل` | `iopath.common.file_io.PathManager.isfile` | دالة |
| `يوباث_كومون_ملف_يو_مسار_ماناجير_يكسيستس` | `iopath.common.file_io.PathManager.exists` | دالة |
| `يوباث_كومون_ملف_يو_مسار_هاندلير` | `iopath.common.file_io.PathHandler` | دالة |
| `يوباث_كومون_ملف_يو_ملف_قفل` | `iopath.common.file_io.file_lock` | دالة |
| `يوباث_كومون_ملف_يو_ناتيف_مسار_هاندلير` | `iopath.common.file_io.NativePathHandler` | دالة |
| `يوباث_كومون_ملف_يو_هتبورل_هاندلير` | `iopath.common.file_io.HTTPURLHandler` | دالة |
| `يوباث_كومون_ملف_يو_واحد_دريف_مسار_هاندلير` | `iopath.common.file_io.OneDrivePathHandler` | دالة |
| `يوباث_كومون_ملف_يو_واحد_دريف_مسار_هاندلير_إنشاء_واحد_دريف_ديريكت_دونلود` | `iopath.common.file_io.OneDrivePathHandler.create_one_drive_direct_download` | دالة |
| `يوباث_كومون_نون_بلوكينج_يو_مسار_بيانات` | `iopath.common.non_blocking_io.PathData` | دالة |
| `يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_IO` | `iopath.common.non_blocking_io.NonBlockingIO` | دالة |
| `يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_IO_أغلق` | `iopath.common.non_blocking_io.NonBlockingIO.close` | دالة |
| `يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_IO_ابحث` | `iopath.common.non_blocking_io.NonBlockingIO.seek` | دالة |
| `يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_IO_اكتب` | `iopath.common.non_blocking_io.NonBlockingIO.write` | دالة |
| `يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_IO_ترونكات` | `iopath.common.non_blocking_io.NonBlockingIO.truncate` | دالة |
| `يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_IO_تيل` | `iopath.common.non_blocking_io.NonBlockingIO.tell` | دالة |
| `يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_IO_ريدابل` | `iopath.common.non_blocking_io.NonBlockingIO.readable` | دالة |
| `يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_IO_سيكابل` | `iopath.common.non_blocking_io.NonBlockingIO.seekable` | دالة |
| `يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_IO_ماناجير` | `iopath.common.non_blocking_io.NonBlockingIOManager` | دالة |
| `يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_IO_ماناجير_جلب_نون_بلوكينج_يو` | `iopath.common.non_blocking_io.NonBlockingIOManager.get_non_blocking_io` | دالة |
| `يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_IO_وريتابل` | `iopath.common.non_blocking_io.NonBlockingIO.writable` | دالة |
| `يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_بوفيريد_IO` | `iopath.common.non_blocking_io.NonBlockingBufferedIO` | دالة |
| `يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_بوفيريد_IO_أغلق` | `iopath.common.non_blocking_io.NonBlockingBufferedIO.close` | دالة |
| `يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_بوفيريد_IO_اكتب` | `iopath.common.non_blocking_io.NonBlockingBufferedIO.write` | دالة |
| `يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_بوفيريد_IO_ريدابل` | `iopath.common.non_blocking_io.NonBlockingBufferedIO.readable` | دالة |
| `يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_بوفيريد_IO_سيكابل` | `iopath.common.non_blocking_io.NonBlockingBufferedIO.seekable` | دالة |
| `يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_بوفيريد_IO_فلوش` | `iopath.common.non_blocking_io.NonBlockingBufferedIO.flush` | دالة |
| `يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_بوفيريد_IO_وريتابل` | `iopath.common.non_blocking_io.NonBlockingBufferedIO.writable` | دالة |
| `يوباث_كومون_يفينت_لوجير_يفينت_لوجير` | `iopath.common.event_logger.EventLogger` | دالة |
| `يوباث_كومون_يفينت_لوجير_يفينت_لوجير_أضف_مفاتيح` | `iopath.common.event_logger.EventLogger.add_keys` | دالة |
| `يوباث_كومون_يفينت_لوجير_يفينت_لوجير_أضف_مفتاح` | `iopath.common.event_logger.EventLogger.add_key` | دالة |
| `يوباث_كومون_يفينت_لوجير_يفينت_لوجير_أضف_وريتير` | `iopath.common.event_logger.EventLogger.add_writer` | دالة |
| `يوباث_كومون_يفينت_لوجير_يفينت_لوجير_سجل_يفينت` | `iopath.common.event_logger.EventLogger.log_event` | دالة |
| `يوباث_كومون_يفينت_لوجير_يفينت_لوجير_ضبط_تسجيل` | `iopath.common.event_logger.EventLogger.set_logging` | دالة |
| `يوباث_كومون_يفينت_لوجير_يفينت_لوجير_هل_تسجيل_ينابليد` | `iopath.common.event_logger.EventLogger.is_logging_enabled` | دالة |
| `يوباث_كومون_س_3_S_3_مسار_هاندلير_CACHE_سوبدير_NAME` | `iopath.common.s3.S3PathHandler.CACHE_SUBDIR_NAME` | ثابت |
| `يوباث_كومون_س_3_S_3_مسار_هاندلير_S3_بريفيكس` | `iopath.common.s3.S3PathHandler.S3_PREFIX` | ثابت |
| `يوباث_كومون_س_3_S_3_مقطع_اقرأ_IO_افتراضي_CHUNK_SIZE` | `iopath.common.s3.S3ChunkReadIO.DEFAULT_CHUNK_SIZE` | ثابت |
| `يوباث_كومون_ملف_يو_مسار_ماناجير_فاكتوري_جلوبال_PATH_ماناجير` | `iopath.common.file_io.PathManagerFactory.GLOBAL_PATH_MANAGER` | ثابت |
| `يوباث_كومون_ملف_يو_هتبورل_هاندلير_MAX_فيلينام_LEN` | `iopath.common.file_io.HTTPURLHandler.MAX_FILENAME_LEN` | ثابت |
| `يوباث_كومون_ملف_يو_واحد_دريف_مسار_هاندلير_ONE_DRIVE_بريفيكس` | `iopath.common.file_io.OneDrivePathHandler.ONE_DRIVE_PREFIX` | ثابت |
| `يوباث_كومون_نون_بلوكينج_يو_نون_بلوكينج_بوفيريد_IO_MAX_بوفير_BYTES` | `iopath.common.non_blocking_io.NonBlockingBufferedIO.MAX_BUFFER_BYTES` | ثابت |
| `يوباث_كومون_يفينت_لوجير_يفينت_لوجير_OP_KEY` | `iopath.common.event_logger.EventLogger.OP_KEY` | ثابت |
| `يوباث_كومون_يفينت_لوجير_يفينت_لوجير_افتراضي_TOPIC` | `iopath.common.event_logger.EventLogger.DEFAULT_TOPIC` | ثابت |
| `يوباث_كومون_يفينت_لوجير_يفينت_لوجير_سامبلينج_بيريود` | `iopath.common.event_logger.EventLogger.SAMPLING_PERIOD` | ثابت |
