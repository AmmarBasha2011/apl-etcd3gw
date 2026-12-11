"""مولّد تلقائياً — مكتبة etcd3gw لـ APL.

مكتبة etcd3gw للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية etcd3gw، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ETCD3GW_FUNCS = {
    "يتكد_3_جو_أنواع_تكسن_ريسبونس": "etcd3gw.types.TxnResponse",
    "يتكد_3_جو_أنواع_ستاتوس_ريسبونس": "etcd3gw.types.StatusResponse",
    "يتكد_3_جو_أنواع_مدى_ريسبونس": "etcd3gw.types.RangeResponse",
    "يتكد_3_جو_أنواع_مفتاح_قيمة": "etcd3gw.types.KeyValue",
    "يتكد_3_جو_أنواع_ميمبير": "etcd3gw.types.Member",
    "يتكد_3_جو_أنواع_واتش_ريسبونس": "etcd3gw.types.WatchResponse",
    "يتكد_3_جو_أنواع_يفينت": "etcd3gw.types.Event",
    "يتكد_3_جو_قفل_قفل": "etcd3gw.lock.Lock",
    "يتكد_3_جو_قفل_قفل_اكوير": "etcd3gw.lock.Lock.acquire",
    "يتكد_3_جو_قفل_قفل_ريفريش": "etcd3gw.lock.Lock.refresh",
    "يتكد_3_جو_قفل_قفل_ريليس": "etcd3gw.lock.Lock.release",
    "يتكد_3_جو_قفل_قفل_هل_اكويريد": "etcd3gw.lock.Lock.is_acquired",
    "يتكد_3_جو_ليس_ليس": "etcd3gw.lease.Lease",
    "يتكد_3_جو_ليس_ليس_ريفريش": "etcd3gw.lease.Lease.refresh",
    "يتكد_3_جو_ليس_ليس_ريفوك": "etcd3gw.lease.Lease.revoke",
    "يتكد_3_جو_ليس_ليس_مدة_حياة": "etcd3gw.lease.Lease.ttl",
    "يتكد_3_جو_ليس_ليس_مفاتيح": "etcd3gw.lease.Lease.keys",
    "يتكد_3_جو_واتش_واتشير": "etcd3gw.watch.Watcher",
    "يتكد_3_جو_واتش_واتشير_إيقاف": "etcd3gw.watch.Watcher.stop",
    "يتكد_3_جو_يكسامبليس_واتشير_مين": "etcd3gw.examples.watcher.main",
    "يتكد_3_جو_يكسامبليس_يتكد_مين": "etcd3gw.examples.etcd.main",
    "يتكد_3_جو_يكسيبتيونس_ابي_فيرسيون_ديسكوفيري_فيليد_خطأ": "etcd3gw.exceptions.ApiVersionDiscoveryFailedError",
    "يتكد_3_جو_يكسيبتيونس_بريكونديتيون_فيليد_خطأ": "etcd3gw.exceptions.PreconditionFailedError",
    "يتكد_3_جو_يكسيبتيونس_كونيكتيون_فيليد_خطأ": "etcd3gw.exceptions.ConnectionFailedError",
    "يتكد_3_جو_يكسيبتيونس_كونيكتيون_مهلة_خطأ": "etcd3gw.exceptions.ConnectionTimeoutError",
    "يتكد_3_جو_يكسيبتيونس_واتش_تيميد_اوت": "etcd3gw.exceptions.WatchTimedOut",
    "يتكد_3_جو_يكسيبتيونس_يتكد_3_استثناء": "etcd3gw.exceptions.Etcd3Exception",
    "يتكد_3_جو_يكسيبتيونس_ينتيرنال_سيرفير_خطأ": "etcd3gw.exceptions.InternalServerError",
}

ETCD3GW_CONSTS = {
    "يتكد_3_جو_قفل_LOCK_بريفيكس": "etcd3gw.lock.LOCK_PREFIX",
    "يتكد_3_جو_قفل_TYPE_تشيكينج": "etcd3gw.lock.TYPE_CHECKING",
    "يتكد_3_جو_قفل_افتراضي_مهلة": "etcd3gw.lock.DEFAULT_TIMEOUT",
    "يتكد_3_جو_ليس_TYPE_تشيكينج": "etcd3gw.lease.TYPE_CHECKING",
    "يتكد_3_جو_واتش_TYPE_تشيكينج": "etcd3gw.watch.TYPE_CHECKING",
    "يتكد_3_جو_وتيلس_LOCK_بريفيكس": "etcd3gw.utils.LOCK_PREFIX",
    "يتكد_3_جو_وتيلس_افتراضي_مهلة": "etcd3gw.utils.DEFAULT_TIMEOUT",
}

IMPORT_MODULES = ['etcd3gw', 'etcd3gw.client', 'etcd3gw.examples.etcd', 'etcd3gw.examples.watcher', 'etcd3gw.exceptions', 'etcd3gw.lease', 'etcd3gw.lock', 'etcd3gw.types', 'etcd3gw.utils', 'etcd3gw.watch']
IMPORT_CHECK = r"(?<![\w.])(?:etcd3gw)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ETCD3GW_HELP = [
    "# etcd3gw - مكتبة etcd3gw للغة APL",
]

_ETCD3GW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _etcd3gw_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ETCD3GW_CONSTS:
        return ETCD3GW_CONSTS[word]
    if word in ETCD3GW_FUNCS:
        return ETCD3GW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ETCD3GW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ETCD3GW_TOKEN.sub(_etcd3gw_replace, text)
