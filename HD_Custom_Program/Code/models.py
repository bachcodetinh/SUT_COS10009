from enum import Enum

class BookingStatus(Enum):
    CONFIRMED = "CONFIRMED"
    CANCELLED = "CANCELLED"

class Room:
    def __init__(self, room_id, room_name, capacity, room_type):
        self.room_id = room_id
        self.room_name = room_name
        self.capacity = capacity
        self.room_type = room_type

    def to_dict(self):
        return {
            'room_id': self.room_id,
            'room_name': self.room_name,
            'capacity': self.capacity,
            'room_type': self.room_type,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            room_id = data['room_id'],
            room_name = data['room_name'],
            capacity = data['capacity'],
            room_type = data['room_type'],
        )

class Booking:
    def __init__(self, booking_id, 
                 room_id, student_id, 
                 student_name, date, start_time, end_time, status):
        self.booking_id = booking_id
        self.room_id = room_id
        self.student_id = student_id
        self.student_name = student_name
        self.date = date
        self.start_time = start_time 
        self.end_time = end_time
        self.status = status

    def overlaps_with(self, new_start_time, new_end_time):
        return self.start_time < new_end_time and self.end_time > new_start_time

    def to_dict(self):
        return {
            'booking_id': self.booking_id,
            'room_id': self.room_id,
            'student_id': self.student_id,
            'student_name': self.student_name,
            'date': self.date,
            'start_time': self.start_time,
            'end_time': self.end_time,
            'status': self.status.value,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            booking_id = data['booking_id'],
            room_id = data['room_id'],
            student_id = data['student_id'],
            student_name = data['student_name'],
            date = data['date'],
            start_time = data['start_time'],
            end_time = data['end_time'],
            status = BookingStatus(data['status']),
        )