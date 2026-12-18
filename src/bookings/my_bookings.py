"""SR-7 View my upcoming bookings - earliest first, with a Today badge."""
from datetime import datetime


def get_upcoming_bookings(db, student_id, now=None):
    now = now or datetime.now()
    bookings = [b for b in db.bookings_for(student_id) if b.end > now]
    bookings.sort(key=lambda b: b.start)
    return [
        {"room": b.room_name, "start": b.start.isoformat(), "end": b.end.isoformat(),
         "today": b.start.date() == now.date()}
        for b in bookings
    ]
