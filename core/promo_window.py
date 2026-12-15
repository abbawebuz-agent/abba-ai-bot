"""Promokod qabul qilish muddati (aksiya yakuni).

PROMO_ENTRY_DEADLINE (env, ISO 8601) — shu vaqtdan boshlab promokodlar
bot va webapp orqali QABUL QILINMAYDI. Standart: 2026-12-16 00:00 (Toshkent),
ya'ni 15-dekabr oxirgi kun. Ochish uchun env'ga PROMO_ENTRY_DEADLINE=off.
Faqat stdlib — Django'siz test qilinadi.
"""
import os
from datetime import datetime, timezone, timedelta

_TASHKENT = timezone(timedelta(hours=5))
_DEFAULT_DEADLINE = "2026-12-16T00:00:00+05:00"


def promo_entry_deadline():
    raw = (os.environ.get("PROMO_ENTRY_DEADLINE") or _DEFAULT_DEADLINE).strip()
    if raw.lower() in ("off", "none", "0", "false", ""):
        return None
    try:
        dt = datetime.fromisoformat(raw)
    except ValueError:
        dt = datetime.fromisoformat(_DEFAULT_DEADLINE)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=_TASHKENT)
    return dt


def promo_entry_closed(now=None):
    deadline = promo_entry_deadline()
    if deadline is None:
        return False
    now = now or datetime.now(timezone.utc)
    return now >= deadline
