"""مولّد تلقائياً — مكتبة taskiq_aio_pika لـ APL.

مكتبة taskiq_aio_pika للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية taskiq_aio_pika، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TASKIQ_AIO_PIKA_FUNCS = {
    "تاسكيق_يو_بيكا_بروكير_بارس_فال": "taskiq_aio_pika.broker.parse_val",
    "تاسكيق_يو_بيكا_بروكير_يو_بيكا_بروكير": "taskiq_aio_pika.broker.AioPikaBroker",
    "تاسكيق_يو_بيكا_بروكير_يو_بيكا_بروكير_ستارتوب": "taskiq_aio_pika.broker.AioPikaBroker.startup",
    "تاسكيق_يو_بيكا_بروكير_يو_بيكا_بروكير_شوتدون": "taskiq_aio_pika.broker.AioPikaBroker.shutdown",
    "تاسكيق_يو_بيكا_بروكير_يو_بيكا_بروكير_كيك": "taskiq_aio_pika.broker.AioPikaBroker.kick",
    "تاسكيق_يو_بيكا_بروكير_يو_بيكا_بروكير_ليستين": "taskiq_aio_pika.broker.AioPikaBroker.listen",
    "تاسكيق_يو_بيكا_بروكير_يو_بيكا_بروكير_ويث_كويوي": "taskiq_aio_pika.broker.AioPikaBroker.with_queue",
    "تاسكيق_يو_بيكا_بروكير_يو_بيكا_بروكير_ويث_كويويس": "taskiq_aio_pika.broker.AioPikaBroker.with_queues",
    "تاسكيق_يو_بيكا_كويوي_كويوي": "taskiq_aio_pika.queue.Queue",
    "تاسكيق_يو_بيكا_كويوي_كويوي_نوع": "taskiq_aio_pika.queue.QueueType",
    "تاسكيق_يو_بيكا_وتيلس_ميرج_اسينك_يتيرابليس": "taskiq_aio_pika.utils.merge_async_iterables",
    "تاسكيق_يو_بيكا_يكستشانج_يكستشانج": "taskiq_aio_pika.exchange.Exchange",
    "تاسكيق_يو_بيكا_يكسيبتيونس_أساس_يو_بيكا_بروكير_خطأ": "taskiq_aio_pika.exceptions.BaseAioPikaBrokerError",
    "تاسكيق_يو_بيكا_يكسيبتيونس_كويوي_نوت_ديكلاريد_خطأ": "taskiq_aio_pika.exceptions.QueueNotDeclaredError",
    "تاسكيق_يو_بيكا_يكسيبتيونس_نو_ستارتوب_خطأ": "taskiq_aio_pika.exceptions.NoStartupError",
    "تاسكيق_يو_بيكا_يكسيبتيونس_يكستشانج_نوت_ديكلاريد_خطأ": "taskiq_aio_pika.exceptions.ExchangeNotDeclaredError",
    "تاسكيق_يو_بيكا_يكسيبتيونس_ينكوريكت_راوتينج_مفتاح_خطأ": "taskiq_aio_pika.exceptions.IncorrectRoutingKeyError",
}

TASKIQ_AIO_PIKA_CONSTS = {
    "تاسكيق_يو_بيكا_كويوي_كويوي_نوع_تدفق": "taskiq_aio_pika.queue.QueueType.STREAM",
    "تاسكيق_يو_بيكا_كويوي_كويوي_نوع_كلاسيك": "taskiq_aio_pika.queue.QueueType.CLASSIC",
    "تاسكيق_يو_بيكا_كويوي_كويوي_نوع_كوروم": "taskiq_aio_pika.queue.QueueType.QUORUM",
}

IMPORT_MODULES = ['taskiq_aio_pika', 'taskiq_aio_pika.broker', 'taskiq_aio_pika.exceptions', 'taskiq_aio_pika.exchange', 'taskiq_aio_pika.queue', 'taskiq_aio_pika.utils']
IMPORT_CHECK = r"(?<![\w.])(?:taskiq_aio_pika)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TASKIQ_AIO_PIKA_HELP = [
    "# taskiq_aio_pika - مكتبة taskiq_aio_pika للغة APL",
]

_TASKIQ_AIO_PIKA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _taskiq_aio_pika_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TASKIQ_AIO_PIKA_CONSTS:
        return TASKIQ_AIO_PIKA_CONSTS[word]
    if word in TASKIQ_AIO_PIKA_FUNCS:
        return TASKIQ_AIO_PIKA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TASKIQ_AIO_PIKA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TASKIQ_AIO_PIKA_TOKEN.sub(_taskiq_aio_pika_replace, text)
