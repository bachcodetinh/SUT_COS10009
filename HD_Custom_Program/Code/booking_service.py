from models import *

def has_conflict(bookings, room_id, date, start_time, end_time, ignore_booking_id=None):
    for b in bookings:
        if b.status == BookingStatus.CONFIRMED and b.booking_id != ignore_booking_id:
            if b.room_id == room_id and b.date == date:
                if b.overlaps_with(start_time, end_time):
                    return True
    return False

def filter_bookings(bookings, query):
    clean_bk = query.strip().lower()
    if not clean_bk:
        return bookings

    results = []
    for b in bookings:
        if (clean_bk in b.student_id.lower() or
            clean_bk in b.room_id.lower() or
            clean_bk in b.date.lower()):
            results.append(b)
    return results

def binary_search_booking(sorted_bookings, target_booking_id):
    low = 0
    high = len(sorted_bookings) - 1

    while low <= high:
        mid = (low + high) // 2
        if sorted_bookings[mid].booking_id == target_booking_id:
            return sorted_bookings[mid]
        elif sorted_bookings[mid].booking_id < target_booking_id:
            low = mid + 1
        else:
            high = mid - 1
    return None