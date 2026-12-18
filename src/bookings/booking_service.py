"""SR-4 Book a study room - booking service."""

MAX_BOOKING_HOURS = 3


class SlotTaken(Exception):
    pass


class BookingTooLong(Exception):
    pass


def book_room(db, student_id, room_id, start, end):
    """Book a room slot. The room row is locked so two students cannot book the same slot."""
    if (end - start).total_seconds() > MAX_BOOKING_HOURS * 3600:
        raise BookingTooLong()
    with db.transaction():
        db.lock_room(room_id)
        if db.has_overlapping_booking(room_id, start, end):
            raise SlotTaken()
        return db.create_booking(student_id, room_id, start, end)
