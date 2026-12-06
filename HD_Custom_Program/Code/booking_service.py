from models import *
from storage_manager import *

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

def _get_sort_tuple(booking, sort_key):
    # Ép room_id về số nguyên để tránh lỗi so sánh chuỗi ("100" < "30")
    room_num = int(booking.room_id) if str(booking.room_id).isdigit() else str(booking.room_id)
    
    if sort_key == "room_id":
        return (room_num, booking.date, int(booking.start_time), int(booking.booking_id))
    elif sort_key == "date":
        return (booking.date, int(booking.start_time), room_num, int(booking.booking_id))
    elif sort_key == "start_time":
        return (int(booking.start_time), booking.date, room_num, int(booking.booking_id))
    else:  # mặc định: booking_id
        return (int(booking.booking_id),)


def sort_bookings(bookings, sort_key="booking_id"):
    if len(bookings) <= 1:
        return list(bookings)

    mid = len(bookings) // 2
    left_half = sort_bookings(bookings[:mid], sort_key)
    right_half = sort_bookings(bookings[mid:], sort_key)

    return _merge(left_half, right_half, sort_key)


def _merge(left, right, sort_key):
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if _get_sort_tuple(left[i], sort_key) <= _get_sort_tuple(right[j], sort_key):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

def create_booking(rooms, bookings, form_data, bookings_file="bookings.json"):
    room_id = form_data.get("room_id", "").strip()
    student_id = form_data.get("student_id", "").strip()
    student_name = form_data.get("student_name", "").strip()
    date = form_data.get("date", "").strip()
    start_time = form_data.get("start_time")
    end_time = form_data.get("end_time")
    valid_ids = [r.room_id for r in rooms]

    if room_id not in valid_ids:
        return False, "Invalid room ID."
    if not student_id or not date:
        return False, "Student ID and Date cannot be empty."
    if start_time is None or end_time is None:
        return False, "Start and end time are required."
    if not (0 <= start_time < end_time <= 1440):
        return False, "Invalid time range."
    if has_conflict(bookings, room_id, date, start_time, end_time):
        return False, "Conflict detected! The room is already booked."

    new_id = 1001 if not bookings else max(b.booking_id for b in bookings) + 1
    new_booking = Booking(new_id, room_id, student_id, student_name, date, start_time, end_time, BookingStatus.CONFIRMED)

    bookings.append(new_booking)
    save_data(bookings_file, bookings)
    return True, f"Booking {new_id} created successfully!"

def update_booking(rooms, bookings, booking_id, new_form_data, bookings_file="bookings.json"):
    sorted_list = sort_bookings(bookings, "booking_id")
    target = binary_search_booking(sorted_list, booking_id)


    room_id = new_form_data.get("room_id", "").strip()
    student_id = new_form_data.get("student_id", "").strip()
    student_name = new_form_data.get("student_name", "").strip()
    date = new_form_data.get("date", "").strip()
    start_time = new_form_data.get("start_time")
    end_time = new_form_data.get("end_time")
    valid_ids = [r.room_id for r in rooms]

    if room_id not in valid_ids:
        return False, "Invalid room ID."
    if not student_id or not date:
        return False, "Student ID and Date cannot be empty."
    if start_time is None or end_time is None:
        return False, "Start and end time are required."
    if not (0 <= start_time < end_time <= 1440):
        return False, "Invalid time range."
    if target is None:
        return False, "Booking ID not found."
    if target.status == BookingStatus.CANCELLED:
        return False, "Booking already cancelled."

    

    if has_conflict(bookings, room_id, date, start_time, end_time, ignore_booking_id = booking_id):
        return False, "Conflict detected! The room is already booked."
    else:
        target.room_id = room_id
        target.student_id = student_id
        target.date = date
        target.student_name = student_name
        target.start_time = start_time
        target.end_time = end_time
        save_data(bookings_file, bookings)
        return True, f"Booking {booking_id} updated successfully!"


def cancel_booking(bookings, booking_id, bookings_file="bookings.json"):
    sorted_list = sort_bookings(bookings, "booking_id")
    target = binary_search_booking(sorted_list, booking_id)

    if target is None:
        return False, "Booking ID not found."
    if target.status == BookingStatus.CANCELLED:
        return False, "Booking already cancelled."

    target.status = BookingStatus.CANCELLED
    save_data(bookings_file, bookings)
    return True, f"Booking {booking_id} cancelled."