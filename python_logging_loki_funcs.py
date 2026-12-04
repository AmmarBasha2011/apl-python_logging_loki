"""مولّد تلقائياً — مكتبة python_logging_loki لـ APL.

مكتبة logging_loki للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية logging_loki، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_LOGGING_LOKI_FUNCS = {
    "تسجيل_لوكي_هاندليرس_لوكي_كويوي_هاندلير": "logging_loki.handlers.LokiQueueHandler",
    "تسجيل_لوكي_هاندليرس_لوكي_هاندلير": "logging_loki.handlers.LokiHandler",
    "تسجيل_لوكي_هاندليرس_لوكي_هاندلير_هاندل_خطأ": "logging_loki.handlers.LokiHandler.handleError",
    "تسجيل_لوكي_هاندليرس_لوكي_هاندلير_يميت": "logging_loki.handlers.LokiHandler.emit",
    "تسجيل_لوكي_يميتير_لوكي_يميتير": "logging_loki.emitter.LokiEmitter",
    "تسجيل_لوكي_يميتير_لوكي_يميتير_V_0": "logging_loki.emitter.LokiEmitterV0",
    "تسجيل_لوكي_يميتير_لوكي_يميتير_V_0_بويلد_بيلود": "logging_loki.emitter.LokiEmitterV0.build_payload",
    "تسجيل_لوكي_يميتير_لوكي_يميتير_V_0_بويلد_لابيلس": "logging_loki.emitter.LokiEmitterV0.build_labels",
    "تسجيل_لوكي_يميتير_لوكي_يميتير_V_1": "logging_loki.emitter.LokiEmitterV1",
    "تسجيل_لوكي_يميتير_لوكي_يميتير_V_1_بويلد_بيلود": "logging_loki.emitter.LokiEmitterV1.build_payload",
    "تسجيل_لوكي_يميتير_لوكي_يميتير_أغلق": "logging_loki.emitter.LokiEmitter.close",
    "تسجيل_لوكي_يميتير_لوكي_يميتير_بويلد_بيلود": "logging_loki.emitter.LokiEmitter.build_payload",
    "تسجيل_لوكي_يميتير_لوكي_يميتير_بويلد_تاجس": "logging_loki.emitter.LokiEmitter.build_tags",
    "تسجيل_لوكي_يميتير_لوكي_يميتير_فورمات_لابيل": "logging_loki.emitter.LokiEmitter.format_label",
}

PYTHON_LOGGING_LOKI_CONSTS = {
}

IMPORT_MODULES = ['logging_loki', 'logging_loki.emitter', 'logging_loki.handlers']
IMPORT_CHECK = r"(?<![\w.])(?:logging_loki)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_LOGGING_LOKI_HELP = [
    "# python_logging_loki - مكتبة logging_loki للغة APL",
]

_PYTHON_LOGGING_LOKI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_logging_loki_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_LOGGING_LOKI_CONSTS:
        return PYTHON_LOGGING_LOKI_CONSTS[word]
    if word in PYTHON_LOGGING_LOKI_FUNCS:
        return PYTHON_LOGGING_LOKI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_LOGGING_LOKI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_LOGGING_LOKI_TOKEN.sub(_python_logging_loki_replace, text)
