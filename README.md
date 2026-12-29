Last updated: 2026-12-06

# مكتبة mozinfo للغة APL

مكتبة mozinfo للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mozinfo`.

## التثبيت

```
عمار مكتبة تحميل mozinfo
```

أو من داخل مشروعك:

```apl
استورد mozinfo
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mozinfo`، فلازم تكون متسطبة:

```
pip install mozinfo
```

## الكلمات اللي بتضيفها

**15 عنصراً عربياً** (الدوال: 13، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `موزينفو_بلاتفورمينفو_اندرويد_ابي_إلى_وس_فيرسيون` | `mozinfo.platforminfo.android_api_to_os_version` | دالة |
| `موزينفو_بلاتفورمينفو_اندرويد_وس_إلى_ابي_فيرسيون` | `mozinfo.platforminfo.android_os_to_api_version` | دالة |
| `موزينفو_بلاتفورمينفو_بلاتفورم_معلومات` | `mozinfo.platforminfo.PlatformInfo` | دالة |
| `موزينفو_بلاتفورمينفو_بلاتفورم_معلومات_إلى_قاموس` | `mozinfo.platforminfo.PlatformInfo.to_dict` | دالة |
| `موزينفو_بلاتفورمينفو_بلاتفورم_معلومات_جلب_فاريانت_بيانات` | `mozinfo.platforminfo.PlatformInfo.get_variant_data` | دالة |
| `موزينفو_بلاتفورمينفو_بلاتفورم_معلومات_جلب_فاريانت_شرط` | `mozinfo.platforminfo.PlatformInfo.get_variant_condition` | دالة |
| `موزينفو_بلاتفورمينفو_بلاتفورم_معلومات_فروم_قاموس` | `mozinfo.platforminfo.PlatformInfo.from_dict` | دالة |
| `موزينفو_موزينفو_اوتبوت_إلى_ملف` | `mozinfo.mozinfo.output_to_file` | دالة |
| `موزينفو_موزينفو_جد_اند_حدّث_فروم_جسون` | `mozinfo.mozinfo.find_and_update_from_json` | دالة |
| `موزينفو_موزينفو_حدّث` | `mozinfo.mozinfo.update` | دالة |
| `موزينفو_موزينفو_سانيتيز` | `mozinfo.mozinfo.sanitize` | دالة |
| `موزينفو_موزينفو_مين` | `mozinfo.mozinfo.main` | دالة |
| `موزينفو_نص_فيرسيون_نص_فيرسيون` | `mozinfo.string_version.StringVersion` | دالة |
| `موزينفو_موزينفو_PR_SET_سيكومب` | `mozinfo.mozinfo.PR_SET_SECCOMP` | ثابت |
| `موزينفو_موزينفو_سيكومب_MODE_صفّي` | `mozinfo.mozinfo.SECCOMP_MODE_FILTER` | ثابت |
