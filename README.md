Last updated: 2026-12-24

# مكتبة acmdrunner للغة APL

مكتبة acmdrunner للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `acmdrunner`.

## التثبيت

```
عمار مكتبة تحميل acmdrunner
```

أو من داخل مشروعك:

```apl
استورد acmdrunner
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `acmdrunner`، فلازم تكون متسطبة:

```
pip install acmdrunner
```

## الكلمات اللي بتضيفها

**13 عنصراً عربياً** (الدوال: 13، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اكمدرونير_ديسباتشير_كوماند_ديسباتشير` | `acmdrunner.dispatcher.CommandDispatcher` | دالة |
| `اكمدرونير_ديسباتشير_كوماند_ديسباتشير_ريجيستير_كوماند` | `acmdrunner.dispatcher.CommandDispatcher.register_command` | دالة |
| `اكمدرونير_ديسباتشير_كوماند_ديسباتشير_قائمة_كل_كوماندس` | `acmdrunner.dispatcher.CommandDispatcher.list_all_commands` | دالة |
| `اكمدرونير_ديسباتشير_كوماند_ديسباتشير_هل_ريجيستيريد` | `acmdrunner.dispatcher.CommandDispatcher.is_registered` | دالة |
| `اكمدرونير_ديسباتشير_كوماند_ديسباتشير_يكسيكوت_كوماند` | `acmdrunner.dispatcher.CommandDispatcher.execute_command` | دالة |
| `اكمدرونير_لودير_حمّل_كوماندس_فروم_ديريكتوري` | `acmdrunner.loader.load_commands_from_directory` | دالة |
| `اكمدرونير_لودير_لودير` | `acmdrunner.loader.Loader` | دالة |
| `اكمدرونير_لودير_لودير_حمّل_فروم_باكاج` | `acmdrunner.loader.Loader.load_from_package` | دالة |
| `اكمدرونير_لودير_لودير_حمّل_فروم_ديريكتوري` | `acmdrunner.loader.Loader.load_from_directory` | دالة |
| `اكمدرونير_يكسيبتيونس_أساس_استثناء` | `acmdrunner.exceptions.BaseException` | دالة |
| `اكمدرونير_يكسيبتيونس_كوماند_الريدي_ريجيستيريد_استثناء` | `acmdrunner.exceptions.CommandAlreadyRegisteredException` | دالة |
| `اكمدرونير_يكسيبتيونس_كوماند_نوت_ريجيستيريد_استثناء` | `acmdrunner.exceptions.CommandNotRegisteredException` | دالة |
| `اكمدرونير_يكسيبتيونس_يمبورت_مودول_خطأ_استثناء` | `acmdrunner.exceptions.ImportModuleErrorException` | دالة |
