from decimal import Decimal, ROUND_HALF_UP

from Data import Data

# EIGMI — پرسشنامهٔ هوش وجودی (بخش وجودی پرسشنامهٔ هوش‌های چندگانهٔ مک‌کنزی): 10 گویه، دو گزینه.
# شمارهٔ گزینه 1 «بلی» با ارزش 1 و 2 «خیر» با ارزش 0؛ ارزش از معنای گزینه می‌آید و «شمارهٔ گزینه − 1»
# کلید را برعکس می‌کند. گویهٔ معکوس ندارد. فقط نمرهٔ کل: شمار «بلی»، 0..10.
#
# نمرهٔ کل به‌صورت {raw, percent} زیر کلید total برمی‌گردد که ریسلو آن را به `total_raw` و
# `total_percent` تخت می‌کند. percent سهم نمره از بیشینه است (خام ÷ 10)، کسری 0..1 با سه رقم
# اعشار، نیمه رو به بالا، با تقسیم دقیق دهدهی. هنجار نیست.
#
# همه‌یا‌هیچ: اگر شمار گویه‌ها 10 نباشد یا حتی یک پاسخ خالی یا جز 1 و 2 باشد، raw و percent هر دو
# None می‌شوند. گویهٔ بی‌پاسخ «خیر» حساب نمی‌شود و صفر جای نمره نمی‌آید. هیچ آلرتی ساخته نمی‌شود.

ITEMS = 10
MAX = 10
VALUES = {'1': 1, '2': 0}


class EIGMI93(Data):
    scores = {'raw': None}

    def scoring_raw(self, score):
        marks = [VALUES.get(str(item.get('user_answered')).strip()) for i, item in self.items()]
        if len(marks) != ITEMS or None in marks:
            score.set('total', {'raw': None, 'percent': None})
            return
        raw = sum(marks)
        score.set('total', {'raw': raw, 'percent': percent(raw, MAX)})


def percent(mark, top):
    """سهم نمره از بیشینه، سه رقم اعشار، نیمه رو به بالا."""
    return float((Decimal(mark) / Decimal(top)).quantize(Decimal('0.001'), rounding=ROUND_HALF_UP))
