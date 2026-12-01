# Lộ Trình Thực Chiến 7 Tiếng: Campus Room Booking System (Chuẩn HD)

**Mục tiêu:** Tự tay hoàn thiện toàn bộ dự án trong 7 tiếng theo chuẩn **COS10009 High Distinction (HD)**, tuân thủ quy định liêm chính học thuật và bám sát bản thiết kế.

---

## Tổng Quan Phân Bổ Thời Gian

| Chặng | Module / File | Nội dung chính | Thời lượng |
| :--- | :--- | :--- | :--- |
| **Chặng 1** | `models.py` | Xây dựng tầng dữ liệu & Trừu tượng hóa (`Enum`, `Class`) | 45 phút |
| **Chặng 2** | `storage_manager.py` | Xử lý lưu trữ dữ liệu bền vững (`JSON`, `try...except`) | 60 phút |
| **Chặng 3** | `booking_service.py` | Logic nghiệp vụ & Thuật toán mức HD (`Merge Sort`, `Binary Search`) | 90 phút |
| **Chặng 4** | `test_harness.py` | Kiểm thử logic tự động theo quy tắc biên (0, 1, 3+ phần tử) | 30 phút |
| **Chặng 5** | `main_ui.py` | Xây dựng Giao diện đồ họa (`tkinter`) & Luồng sự kiện | 135 phút |
| **Chặng 6** | Toàn bộ dự án | Viết Comment chuyên sâu ("Tại sao"), kiểm tra quy tắc & Chụp ảnh minh chứng | 60 phút |
| **Tổng cộng** | | | **420 phút (7 tiếng)** |

---

## Chi Tiết Từng Bước Thực Hiện

### Chặng 1: Xây dựng tầng dữ liệu & Trừu tượng hóa (`models.py`) — [45 phút]
* **Mục tiêu:** Tạo ra các kiểu dữ liệu tùy chỉnh (Custom Data Types) để biểu diễn trạng thái, phòng học và đơn đặt phòng, chứng minh tính trừu tượng (Abstraction) cho mức HD.
* **Khái niệm kỹ thuật cần áp dụng:** `Enum` (kiểu liệt kê), `Class` (lớp đối tượng), và phương thức kiểm tra logic nội tại (Encapsulation).
* **Danh sách việc cần làm (Checklist):**
  * [ ] Tạo class `BookingStatus` kế thừa từ `Enum` với hai giá trị `CONFIRMED` và `CANCELLED`.
  * [ ] Tạo class `Room` chứa các thuộc tính: `room_id`, `room_name`, `capacity`, và `room_type` (dạng Dictionary).
  * [ ] Tạo class `Booking` chứa đầy đủ thông tin đặt phòng (`booking_id`, `room_id`, `student_id`, `student_name`, `date`, `start_time`, `end_time`, `status`).
  * [ ] Viết phương thức `overlaps_with(self, start_time, end_time)` trong `Booking` để tự kiểm tra xem khung giờ mới có đè lên khung giờ của chính nó hay không.
  * [ ] Viết các phương thức hỗ trợ chuyển đổi `to_dict()` và `from_dict()` để phục vụ việc đọc/ghi file ở Chặng 2.
* **Ví dụ minh họa khái niệm (Độc lập với bài của bạn):**
  ```python
  from enum import Enum

  class OrderStatus(Enum):
      PAID = "PAID"
      VOID = "VOID"

  class TimeBlock:
      def __init__(self, start_min, end_min):
          self.start_min = start_min
          self.end_min = end_min

      # Phương thức đóng gói logic so sánh khoảng thời gian
      def is_overlapping(self, other_start, other_end):
          return self.start_min < other_end and self.end_min > other_start
  ```

---

### Chặng 2: Xử lý lưu trữ dữ liệu bền vững (`storage_manager.py`) — [60 phút]
* **Mục tiêu:** Viết hàm `load_data()` và `save_data()` để đọc/ghi danh sách phòng và đơn đặt phòng ra file cục bộ (`JSON`), đảm bảo dữ liệu không mất khi tắt ứng dụng.
* **Khái niệm kỹ thuật cần áp dụng:** Đọc/ghi file (`with open`), lập trình phòng thủ (`try...except FileNotFoundError`, `json.JSONDecodeError`), và Serialization/Deserialization.
* **Danh sách việc cần làm (Checklist):**
  * [ ] Tạo sẵn một file `rooms.json` mẫu chứa khoảng 4–5 phòng học của trường (đầy đủ `room_id`, `room_name`, `capacity`, `room_type`).
  * [ ] Viết `load_data(rooms_file, bookings_file)`: Đọc file JSON, biến từng dictionary thành đối tượng `Room` và `Booking` rồi đưa vào list. Nếu chưa có file `bookings.json`, trả về list rỗng `[]` thay vì làm sập chương trình.
  * [ ] Viết `save_data(bookings_file, bookings)`: Chuyển từng đối tượng `Booking` trong list thành dictionary (lưu ý chuyển `Enum` sang chuỗi `.value`) và ghi đè ra file.
* **Ví dụ minh họa khái niệm:**
  ```python
  import json

  def save_items(filepath, item_list):
      # Chuyển list các object thành list các dict để ghi JSON
      serializable_data = [item.to_dict() for item in item_list]
      with open(filepath, "w", encoding="utf-8") as f:
          json.dump(serializable_data, f, indent=4)
  ```

---

### Chặng 3: Logic nghiệp vụ & Thuật toán mức HD (`booking_service.py`) — [90 phút]
* **Mục tiêu:** Hoàn thiện toàn bộ "bộ não" xử lý và tích hợp 2 thuật toán ăn điểm HD: **Merge Sort** và **Binary Search**.
* **Khái niệm kỹ thuật cần áp dụng:** Đệ quy chia để trị (`Merge Sort` - $O(n \log n)$), tìm kiếm nhị phân trên mảng đã sắp xếp (`Binary Search` - $O(\log n)$), và truyền tham chiếu danh sách (Pass by reference) mà không dùng biến toàn cục.
* **Danh sách việc cần làm (Checklist):**
  * [ ] `has_conflict(bookings, room_id, date, start_time, end_time, ignore_booking_id=None)`: Duyệt qua các đơn `CONFIRMED` cùng phòng và cùng ngày (bỏ qua `ignore_booking_id` nếu đang sửa đơn), gọi phương thức kiểm tra trùng giờ đã viết ở Chặng 1.
  * [ ] `create_booking(rooms, bookings, form_data)`: Kiểm tra dữ liệu đầu vào hợp lệ (`room_id` tồn tại, chuỗi không rỗng, `0 <= start_time < end_time <= 1440`), gọi `has_conflict()`, thêm `Booking` mới và gọi `save_data()`.
  * [ ] `update_booking(rooms, bookings, booking_id, new_form_data)`: Tìm đơn bằng `binary_search_booking()`, kiểm tra trùng lịch với `ignore_booking_id=booking_id`, cập nhật thời gian mới và gọi `save_data()`.
  * [ ] `cancel_booking(bookings, booking_id)`: Tìm đơn bằng `binary_search_booking()`, đổi trạng thái sang `BookingStatus.CANCELLED` và gọi `save_data()`.
  * [ ] `filter_bookings(bookings, query)`: Lọc danh sách theo `date`, `room_id`, hoặc `student_id`.
  * [ ] `sort_bookings(bookings, sort_key)`: Tự cài đặt thuật toán **Merge Sort** để sắp xếp danh sách đặt phòng theo `booking_id`, `date`, hoặc `start_time`.
  * [ ] `binary_search_booking(sorted_bookings, target_booking_id)`: Tự cài đặt **Binary Search** để tìm chính xác một đơn đặt phòng theo `booking_id`.
* **Ví dụ minh họa khái niệm (Binary Search):**
  ```python
  # Minh họa Binary Search trên danh sách đã sắp xếp tăng dần theo id
  def find_by_id(sorted_records, target_id):
      low = 0
      high = len(sorted_records) - 1
      while low <= high:
          mid = (low + high) // 2
          if sorted_records[mid].id == target_id:
              return sorted_records[mid]
          elif sorted_records[mid].id < target_id:
              low = mid + 1
          else:
              high = mid - 1
      return None
  ```

---

### Chặng 4: Kiểm thử logic bằng Test Harness (`test_harness.py`) — [30 phút]
* **Mục tiêu:** Chạy kiểm thử tự động các hàm ở Chặng 3 trước khi kết nối với giao diện. Đây là minh chứng cực mạnh cho tư duy kỹ thuật khi phỏng vấn.
* **Khái niệm kỹ thuật cần áp dụng:** Quy tắc kiểm thử biên (**0 phần tử, 1 phần tử, 3+ phần tử**) và câu lệnh `assert`.
* **Danh sách việc cần làm (Checklist):**
  * [ ] Tạo một file chạy độc lập (`test_harness.py`), khởi tạo dữ liệu giả lập (0 booking, 1 booking, 3+ booking trùng giờ, sát giờ và không trùng giờ).
  * [ ] Dùng `assert` kiểm tra `has_conflict()` với các ca biên (ví dụ: `09:00–10:00` và `10:00–11:00` phải trả về `False`; đơn `CANCELLED` phải trả về `False`).
  * [ ] Dùng `assert` kiểm tra `sort_bookings()` và `binary_search_booking()` trên danh sách rỗng, 1 phần tử, và nhiều phần tử chưa sắp xếp.

---

### Chặng 5: Xây dựng Giao diện đồ họa (`main_ui.py`) — [135 phút]
* **Mục tiêu:** Kết nối toàn bộ logic phía dưới lên giao diện trực quan (`tkinter`) qua các hàm `draw_ui()`, `handle_user_input()`, và `main()`.
* **Khái niệm kỹ thuật cần áp dụng:** Event-driven programming (Lập trình hướng sự kiện), bố cục (`grid` / `pack`), bảng hiển thị (`ttk.Treeview`), và hộp nhập liệu (`Entry`, `Combobox`).
* **Danh sách việc cần làm (Checklist):**
  * [ ] Chia cửa sổ chính thành 3 khu vực rõ ràng:
    1. **Bên trái:** Danh sách phòng học hiện có kèm sức chứa và trang thiết bị.
    2. **Ở giữa:** Form nhập/sửa thông tin đặt phòng (Chọn phòng, Nhập Student ID, Tên, Ngày, Giờ bắt đầu, Giờ kết thúc).
    3. **Bên phải:** Bảng danh sách đặt phòng (`Treeview`) kèm thanh tìm kiếm (`Filter`) và nút sắp xếp (`Sort`).
  * [ ] Gắn các nút bấm (`Create`, `Update`, `Cancel`, `Search`, `Sort`) vào hàm điều phối `handle_user_input()`.
  * [ ] Hiển thị thông báo trạng thái (thành công màu xanh, trùng lịch hoặc lỗi nhập liệu báo đỏ) lên banner phản hồi trên UI.
  * [ ] Đảm bảo dữ liệu `rooms` và `bookings` được khởi tạo trong `main()` và truyền qua tham số, không dùng biến toàn cục.
* **Ví dụ minh họa khái niệm (Tkinter cơ bản):**
  ```python
  import tkinter as tk

  root = tk.Tk()
  root.title("Demo UI")

  entry_name = tk.Entry(root)
  entry_name.pack(pady=5)

  def on_button_click():
      val = entry_name.get()
      lbl_status.config(text=f"Đã nhận: {val}")

  btn = tk.Button(root, text="Xác nhận", command=on_button_click)
  btn.pack(pady=5)

  lbl_status = tk.Label(root, text="Sẵn sàng")
  lbl_status.pack()

  root.mainloop()
  ```

---

### Chặng 6: Đánh bóng, Viết Comment chuyên sâu & Chụp ảnh minh chứng — [60 phút]
* **Mục tiêu:** Hoàn thiện các tiêu chí cuối cùng của Rubric HD để sẵn sàng nộp bài và phỏng vấn.
* **Danh sách việc cần làm (Checklist):**
  * [ ] **Viết Comment giải thích "TẠI SAO" (Meaningful insights):** Ở đầu mỗi file và mỗi hàm phức tạp (`Merge Sort`, `Binary Search`, `has_conflict`), viết docstring giải thích lý do chọn giải thuật này (ví dụ: *tại sao lưu thời gian bằng số phút từ nửa đêm giúp phép kiểm tra giao nhau chỉ mất $O(1)$*).
  * [ ] **Kiểm tra lại quy tắc code:** Đảm bảo không có biến toàn cục (Global variables), không dùng `goto`, tên biến/hàm khớp 100% với file Design Report.
  * [ ] **Chụp ảnh màn hình (Screenshots):** Chụp lại lúc ứng dụng khởi động, lúc đặt phòng thành công, lúc cảnh báo trùng lịch, lúc sửa/hủy phòng, lúc tìm kiếm/sắp xếp và lúc chạy `test_harness.py` thành công để đính kèm vào Portfolio.