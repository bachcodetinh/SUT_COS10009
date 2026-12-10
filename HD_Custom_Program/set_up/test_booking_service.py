import os
from models import Room, Booking, BookingStatus
from booking_service import (
    has_conflict,
    create_booking,
    update_booking,
    cancel_booking,
    filter_bookings,
    sort_bookings,
    binary_search_booking,
)

TEST_FILE = "test_bookings_temp.json"

def cleanup():
    if os.path.exists(TEST_FILE):
        os.remove(TEST_FILE)

def run_tests():
    print("=== BẮT ĐẦU CHẠY TEST HARNESS (COS10009) ===")
    cleanup()

    sample_rooms = [
        Room("301", "Truong Gia Binh", 10, {"category": "Lecture Room"}),
        Room("304", "Media", 20, {"category": "Media Room"}),
    ]

    # 1. Test quy tắc 0 phần tử (Empty List)
    empty_list = []
    assert sort_bookings(empty_list, "booking_id") == []
    assert binary_search_booking(empty_list, 1001) is None
    assert has_conflict(empty_list, "301", "2026-12-05", 540, 600) is False
    print("[PASS] 1. Kiểm thử danh sách rỗng (0 phần tử)")

    # 2. Test quy tắc 1 phần tử & Tạo booking hợp lệ
    bookings = []
    ok, msg = create_booking(sample_rooms, bookings, {
        "room_id": "301",
        "student_id": "SWC00082",
        "student_name": "Le Ba Cao Minh",
        "date": "2026-12-05",
        "start_time": 540,  # 09:00
        "end_time": 600     # 10:00
    }, TEST_FILE)
    assert ok is True and len(bookings) == 1
    assert len(sort_bookings(bookings, "booking_id")) == 1
    assert binary_search_booking(bookings, 1001).student_id == "SWC00082"
    assert binary_search_booking(bookings, 9999) is None
    print("[PASS] 2. Kiểm thử 1 phần tử & Tạo booking thành công")

    # 3. Test biên thời gian (Boundary Conflict Tests)
    # Trùng một phần (09:30 - 10:30) -> Phải báo trùng (True)
    assert has_conflict(bookings, "301", "2026-12-05", 570, 630) is True
    # Sát giờ liền kề (10:00 - 11:00) -> Không trùng (False)
    assert has_conflict(bookings, "301", "2026-12-05", 600, 660) is False
    # Khác phòng cùng giờ -> Không trùng (False)
    assert has_conflict(bookings, "304", "2026-12-05", 540, 600) is False
    print("[PASS] 3. Kiểm thử biên thời gian (Sát giờ vs Trùng giờ)")

    # 4. Test 3+ phần tử, Merge Sort & Binary Search
    create_booking(sample_rooms, bookings, {
        "room_id": "304", "student_id": "SWC00001", "student_name": "Student A",
        "date": "2026-12-07", "start_time": 840, "end_time": 900
    }, TEST_FILE)
    create_booking(sample_rooms, bookings, {
        "room_id": "301", "student_id": "SWC00002", "student_name": "Student B",
        "date": "2026-12-06", "start_time": 600, "end_time": 720
    }, TEST_FILE)

    sorted_by_date = sort_bookings(bookings, "date")
    assert [b.date for b in sorted_by_date] == ["2026-12-05", "2026-12-06", "2026-12-07"]
    found = binary_search_booking(sort_bookings(bookings, "booking_id"), 1003)
    assert found is not None and found.student_name == "Student B"
    print("[PASS] 4. Kiểm thử 3+ phần tử, Merge Sort (O(n log n)) & Binary Search (O(log n))")

    # 5. Test Update không tự xung đột với chính nó (ignore_booking_id)
    ok_upd, _ = update_booking(sample_rooms, bookings, 1001, {
        "room_id": "301", "student_id": "SWC00082", "student_name": "Le Ba Cao Minh",
        "date": "2026-12-05", "start_time": 540, "end_time": 630  # Mở rộng thêm 30p
    }, TEST_FILE)
    assert ok_upd is True and bookings[0].end_time == 630
    print("[PASS] 5. Kiểm thử cập nhật lịch đặt phòng (ignore_booking_id)")

    # 6. Test hủy booking và tái sử dụng khung giờ đã hủy
    ok_cancel, _ = cancel_booking(bookings, 1001, TEST_FILE)
    assert ok_cancel is True and bookings[0].status == BookingStatus.CANCELLED
    assert has_conflict(bookings, "301", "2026-12-05", 540, 600) is False
    assert len(filter_bookings(bookings, "SWC00002")) == 1
    print("[PASS] 6. Kiểm thử hủy lịch, giải phóng slot & tìm kiếm/lọc")

    cleanup()
    print("=== TẤT CẢ CÁC TEST ĐỀU VƯỢT QUA (100% PASSED) ===")

if __name__ == "__main__":
    run_tests()