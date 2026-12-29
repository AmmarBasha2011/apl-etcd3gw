Last updated: 2026-12-11

# مكتبة etcd3gw للغة APL

مكتبة etcd3gw للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `etcd3gw`.

## التثبيت

```
عمار مكتبة تحميل etcd3gw
```

أو من داخل مشروعك:

```apl
استورد etcd3gw
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `etcd3gw`، فلازم تكون متسطبة:

```
pip install etcd3gw
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 28، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يتكد_3_جو_أنواع_تكسن_ريسبونس` | `etcd3gw.types.TxnResponse` | دالة |
| `يتكد_3_جو_أنواع_ستاتوس_ريسبونس` | `etcd3gw.types.StatusResponse` | دالة |
| `يتكد_3_جو_أنواع_مدى_ريسبونس` | `etcd3gw.types.RangeResponse` | دالة |
| `يتكد_3_جو_أنواع_مفتاح_قيمة` | `etcd3gw.types.KeyValue` | دالة |
| `يتكد_3_جو_أنواع_ميمبير` | `etcd3gw.types.Member` | دالة |
| `يتكد_3_جو_أنواع_واتش_ريسبونس` | `etcd3gw.types.WatchResponse` | دالة |
| `يتكد_3_جو_أنواع_يفينت` | `etcd3gw.types.Event` | دالة |
| `يتكد_3_جو_قفل_قفل` | `etcd3gw.lock.Lock` | دالة |
| `يتكد_3_جو_قفل_قفل_اكوير` | `etcd3gw.lock.Lock.acquire` | دالة |
| `يتكد_3_جو_قفل_قفل_ريفريش` | `etcd3gw.lock.Lock.refresh` | دالة |
| `يتكد_3_جو_قفل_قفل_ريليس` | `etcd3gw.lock.Lock.release` | دالة |
| `يتكد_3_جو_قفل_قفل_هل_اكويريد` | `etcd3gw.lock.Lock.is_acquired` | دالة |
| `يتكد_3_جو_ليس_ليس` | `etcd3gw.lease.Lease` | دالة |
| `يتكد_3_جو_ليس_ليس_ريفريش` | `etcd3gw.lease.Lease.refresh` | دالة |
| `يتكد_3_جو_ليس_ليس_ريفوك` | `etcd3gw.lease.Lease.revoke` | دالة |
| `يتكد_3_جو_ليس_ليس_مدة_حياة` | `etcd3gw.lease.Lease.ttl` | دالة |
| `يتكد_3_جو_ليس_ليس_مفاتيح` | `etcd3gw.lease.Lease.keys` | دالة |
| `يتكد_3_جو_واتش_واتشير` | `etcd3gw.watch.Watcher` | دالة |
| `يتكد_3_جو_واتش_واتشير_إيقاف` | `etcd3gw.watch.Watcher.stop` | دالة |
| `يتكد_3_جو_يكسامبليس_واتشير_مين` | `etcd3gw.examples.watcher.main` | دالة |
| `يتكد_3_جو_يكسامبليس_يتكد_مين` | `etcd3gw.examples.etcd.main` | دالة |
| `يتكد_3_جو_يكسيبتيونس_ابي_فيرسيون_ديسكوفيري_فيليد_خطأ` | `etcd3gw.exceptions.ApiVersionDiscoveryFailedError` | دالة |
| `يتكد_3_جو_يكسيبتيونس_بريكونديتيون_فيليد_خطأ` | `etcd3gw.exceptions.PreconditionFailedError` | دالة |
| `يتكد_3_جو_يكسيبتيونس_كونيكتيون_فيليد_خطأ` | `etcd3gw.exceptions.ConnectionFailedError` | دالة |
| `يتكد_3_جو_يكسيبتيونس_كونيكتيون_مهلة_خطأ` | `etcd3gw.exceptions.ConnectionTimeoutError` | دالة |
| `يتكد_3_جو_يكسيبتيونس_واتش_تيميد_اوت` | `etcd3gw.exceptions.WatchTimedOut` | دالة |
| `يتكد_3_جو_يكسيبتيونس_يتكد_3_استثناء` | `etcd3gw.exceptions.Etcd3Exception` | دالة |
| `يتكد_3_جو_يكسيبتيونس_ينتيرنال_سيرفير_خطأ` | `etcd3gw.exceptions.InternalServerError` | دالة |
| `يتكد_3_جو_قفل_LOCK_بريفيكس` | `etcd3gw.lock.LOCK_PREFIX` | ثابت |
| `يتكد_3_جو_قفل_TYPE_تشيكينج` | `etcd3gw.lock.TYPE_CHECKING` | ثابت |
| `يتكد_3_جو_قفل_افتراضي_مهلة` | `etcd3gw.lock.DEFAULT_TIMEOUT` | ثابت |
| `يتكد_3_جو_ليس_TYPE_تشيكينج` | `etcd3gw.lease.TYPE_CHECKING` | ثابت |
| `يتكد_3_جو_واتش_TYPE_تشيكينج` | `etcd3gw.watch.TYPE_CHECKING` | ثابت |
| `يتكد_3_جو_وتيلس_LOCK_بريفيكس` | `etcd3gw.utils.LOCK_PREFIX` | ثابت |
| `يتكد_3_جو_وتيلس_افتراضي_مهلة` | `etcd3gw.utils.DEFAULT_TIMEOUT` | ثابت |
