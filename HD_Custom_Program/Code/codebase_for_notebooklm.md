
# File: booking_service.py
```py
from models import *
from storage_manager import *

# --- CONFLICT DETECTION ---
# Iterates through all confirmed bookings on the same room and date to check for time overlaps.
# `ignore_booking_id` allows a booking being updated to ignore itself during conflict checks.
def has_conflict(bookings, room_id, date, start_time, end_time, ignore_booking_id=None):
    for b in bookings:
        if b.status == BookingStatus.CONFIRMED and b.booking_id != ignore_booking_id:
            if b.room_id == room_id and b.date == date:
                if b.overlaps_with(start_time, end_time):
                    return True
    return False

# --- LINEAR SEARCH / FILTERING ---
# Filters bookings by matching a case-insensitive substring against student_id, room_id, or date.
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

# --- BINARY SEARCH ---
# Performs O(log n) lookup for a specific booking by ID on a pre-sorted list of bookings.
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

# --- MERGE SORT & HELPER ---
# Builds a composite tuple for multi-level sorting based on the chosen primary sort key.
def _get_sort_tuple(booking, sort_key):
    # Cast room_id to int so numeric room IDs sort properly (e.g., 30 before 100)
    room_num = int(booking.room_id) if str(booking.room_id).isdigit() else str(booking.room_id)
    
    if sort_key == "room_id":
        return (room_num, booking.date, int(booking.start_time), int(booking.booking_id))
    elif sort_key == "date":
        return (booking.date, int(booking.start_time), room_num, int(booking.booking_id))
    elif sort_key == "start_time":
        return (int(booking.start_time), booking.date, room_num, int(booking.booking_id))
    else:  # Default: sort by booking_id
        return (int(booking.booking_id),)

# Recursively divides the bookings list into halves and merges them in O(n log n) time.
def sort_bookings(bookings, sort_key="booking_id"):
    if len(bookings) <= 1:
        return list(bookings)

    mid = len(bookings) // 2
    left_half = sort_bookings(bookings[:mid], sort_key)
    right_half = sort_bookings(bookings[mid:], sort_key)

    return _merge(left_half, right_half, sort_key)

# Combines two sorted sub-lists into a single sorted list using _get_sort_tuple for comparisons.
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

# --- CREATE BOOKING ---
# Validates form inputs, checks room availability, generates an auto-incrementing ID, and saves to JSON.
def create_booking(rooms, bookings, form_data, bookings_file="bookings.json"):
    room_id = form_data.get("room_id", "").strip()
    student_id = form_data.get("student_id", "").strip()
    student_name = form_data.get("student_name", "").strip()
    date = form_data.get("date", "").strip()
    start_time = form_data.get("start_time")
    end_time = form_data.get("end_time")
    valid_ids = [r.room_id for r in rooms]

    # Input validation rules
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

    # Generate sequential ID starting at 1001, instantiate Booking, and persist
    new_id = 1001 if not bookings else max(b.booking_id for b in bookings) + 1
    new_booking = Booking(new_id, room_id, student_id, student_name, date, start_time, end_time, BookingStatus.CONFIRMED)

    bookings.append(new_booking)
    save_data(bookings_file, bookings)
    return True, f"Booking {new_id} created successfully!"

# --- UPDATE BOOKING ---
# Locates an existing booking via binary search, validates changes, checks conflicts, and updates fields.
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

    # Validate inputs and target booking state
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

    
    # Check for time conflicts while excluding the booking currently being edited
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

# --- CANCEL BOOKING ---
# Finds a booking by ID via binary search and marks its status as CANCELLED (soft delete).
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
```

# File: main_ui.py
```py
import tkinter as tk
from tkinter import ttk, messagebox
from storage_manager import load_data, save_data
from booking_service import (
    create_booking,
    update_booking,
    cancel_booking,
    filter_bookings,
    sort_bookings,
)

# File path constants
ROOMS_FILE = "rooms.json"
BOOKINGS_FILE = "bookings.json"

# --- TIME CONVERSION HELPERS ---
# Converts integer minutes from midnight (e.g., 540) into "HH:MM" string ("09:00").
def minutes_to_hhmm(minutes):
    return f"{minutes // 60:02d}:{minutes % 60:02d}"

# Parses and validates an "HH:MM" string into integer minutes from midnight (0 to 1440).
def hhmm_to_minutes(time_str):
    parts = time_str.strip().split(":")
    if len(parts) != 2:
        raise ValueError("Time must be in HH:MM format.")
    hours, mins = int(parts[0]), int(parts[1])
    if not (0 <= hours <= 24 and 0 <= mins < 60):
        raise ValueError("Invalid hour or minute value.")
    total = hours * 60 + mins
    if total > 1440:
        raise ValueError("Time cannot exceed 24:00.")
    return total

# --- MAIN GUI SETUP ---
def draw_ui(root, rooms, bookings):
    # Configure main window properties
    root.title("Student HQ - Campus Room Booking System (COS10009 HD)")
    root.geometry("1180x680")
    root.configure(bg="#f4f6f9")

    # Local dictionary to track active selection and filtered list without global variables
    ui_state = {
        "selected_booking_id": None,
        "displayed_bookings": list(bookings),
    }

    # --- TOP HEADER BANNER ---
    header = tk.Frame(root, bg="#1e293b", height=55)
    header.pack(fill=tk.X)
    tk.Label(
        header,
        text="STUDENT HQ  |  CAMPUS ROOM BOOKING MANAGEMENT",
        font=("Segoe UI", 14, "bold"),
        fg="white",
        bg="#1e293b",
    ).pack(side=tk.LEFT, padx=20, pady=12)

    # --- TWO-COLUMN LAYOUT CONTAINERS ---
    main_frame = tk.Frame(root, bg="#f4f6f9")
    main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=12)

    left_panel = tk.Frame(main_frame, bg="#f4f6f9", width=410)
    left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 12))
    left_panel.pack_propagate(False) # Lock left panel width

    right_panel = tk.Frame(main_frame, bg="#f4f6f9")
    right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

    # --- ROOMS DIRECTORY TABLE (LEFT TOP) ---
    room_frame = tk.LabelFrame(
        left_panel, text=" Campus Rooms Directory ", font=("Segoe UI", 10, "bold"), bg="white", padx=8, pady=8
    )
    room_frame.pack(fill=tk.X, pady=(0, 12))

    room_cols = ("id", "name", "cap", "type")
    room_tree = ttk.Treeview(room_frame, columns=room_cols, show="headings", height=6)
    room_tree.heading("id", text="ID")
    room_tree.heading("name", text="Room Name")
    room_tree.heading("cap", text="Cap")
    room_tree.heading("type", text="Category")
    room_tree.column("id", width=45, anchor="center")
    room_tree.column("name", width=125)
    room_tree.column("cap", width=45, anchor="center")
    room_tree.column("type", width=135)
    room_tree.pack(fill=tk.X)

    # Populate rooms table from loaded Room objects
    for r in rooms:
        cat = r.room_type.get("category", "General") if isinstance(r.room_type, dict) else str(r.room_type)
        room_tree.insert("", tk.END, values=(r.room_id, r.room_name, r.capacity, cat))

    # --- RESERVATION INPUT FORM (LEFT BOTTOM) ---
    form_frame = tk.LabelFrame(
        left_panel, text=" Reservation Details ", font=("Segoe UI", 10, "bold"), bg="white", padx=12, pady=10
    )
    form_frame.pack(fill=tk.BOTH, expand=True)

    # Form state variables with default sample values
    room_options = [f"{r.room_id} - {r.room_name} (Cap: {r.capacity})" for r in rooms]
    room_var = tk.StringVar(value=room_options[0] if room_options else "")
    student_id_var = tk.StringVar(value="SWC00082")
    student_name_var = tk.StringVar(value="Le Ba Cao Minh")
    date_var = tk.StringVar(value="2026-12-05")
    start_var = tk.StringVar(value="09:00")
    end_var = tk.StringVar(value="11:00")
    selected_lbl_var = tk.StringVar(value="Mode: Create New Booking")

    # Mode indicator label (Create vs Edit)
    tk.Label(form_frame, textvariable=selected_lbl_var, font=("Segoe UI", 9, "italic"), fg="#2563eb", bg="white").grid(
        row=0, column=0, columnspan=2, sticky="w", pady=(0, 8)
    )

    # Dynamically render form labels and input widgets in a grid
    fields = [
        ("Select Room:", ttk.Combobox(form_frame, textvariable=room_var, values=room_options, state="readonly", width=28)),
        ("Student ID:", ttk.Entry(form_frame, textvariable=student_id_var, width=31)),
        ("Student Name:", ttk.Entry(form_frame, textvariable=student_name_var, width=31)),
        ("Date (YYYY-MM-DD):", ttk.Entry(form_frame, textvariable=date_var, width=31)),
        ("Start Time (HH:MM):", ttk.Entry(form_frame, textvariable=start_var, width=31)),
        ("End Time (HH:MM):", ttk.Entry(form_frame, textvariable=end_var, width=31)),
    ]

    # --- SEARCH & SORT TOOLBAR (RIGHT TOP) ---
    for idx, (label_text, widget) in enumerate(fields, start=1):
        tk.Label(form_frame, text=label_text, bg="white", font=("Segoe UI", 9)).grid(row=idx, column=0, sticky="w", pady=5)
        widget.grid(row=idx, column=1, sticky="w", pady=5, padx=(8, 0))

    btn_frame = tk.Frame(form_frame, bg="white")
    btn_frame.grid(row=7, column=0, columnspan=2, pady=(14, 4))

    # --- SEARCH & SORT TOOLBAR (RIGHT TOP) ---
    toolbar = tk.LabelFrame(
        right_panel, text=" Search & Sort (Merge Sort) ", font=("Segoe UI", 10, "bold"), bg="white", padx=10, pady=8
    )
    toolbar.pack(fill=tk.X, pady=(0, 12))

    search_var = tk.StringVar()
    sort_var = tk.StringVar(value="booking_id")

    tk.Label(toolbar, text="Filter (Student/Room/Date):", bg="white").pack(side=tk.LEFT)
    search_entry = ttk.Entry(toolbar, textvariable=search_var, width=22)
    search_entry.pack(side=tk.LEFT, padx=6)

    tk.Label(toolbar, text="Sort By:", bg="white").pack(side=tk.LEFT, padx=(10, 4))
    sort_combo = ttk.Combobox(
        toolbar, textvariable=sort_var, values=["booking_id", "date", "start_time", "room_id"], state="readonly", width=13
    )
    sort_combo.pack(side=tk.LEFT, padx=4)

    # --- BOOKINGS DATA TABLE (RIGHT CENTER) ---
    table_frame = tk.LabelFrame(
        right_panel, text=" Active & Historical Reservations ", font=("Segoe UI", 10, "bold"), bg="white", padx=8, pady=8
    )
    table_frame.pack(fill=tk.BOTH, expand=True)

    cols = ("id", "room", "student_id", "student_name", "date", "time", "status")
    booking_tree = ttk.Treeview(table_frame, columns=cols, show="headings")
    headings = {
        "id": ("ID", 55),
        "room": ("Room", 60),
        "student_id": ("Student ID", 95),
        "student_name": ("Student Name", 150),
        "date": ("Date", 95),
        "time": ("Time Slot", 105),
        "status": ("Status", 95),
    }
    for col, (title, width) in headings.items():
        booking_tree.heading(col, text=title)
        booking_tree.column(col, width=width, anchor="center" if col not in ("student_name",) else "w")

    scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=booking_tree.yview)
    booking_tree.configure(yscroll=scrollbar.set)
    booking_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    # --- BOTTOM STATUS BAR ---
    status_var = tk.StringVar(value="Ready. Loaded rooms and bookings successfully.")
    status_bar = tk.Label(
        root, textvariable=status_var, bd=1, relief=tk.SUNKEN, anchor=tk.W, bg="#e2e8f0", font=("Segoe UI", 9), padx=10
    )
    status_bar.pack(side=tk.BOTTOM, fill=tk.X)

    # --- EVENT CONTROLLER ---
    # Central dispatcher handling REFRESH, CLEAR, CREATE, UPDATE, and CANCEL actions.
    def handle_user_input(action):
        if action == "REFRESH":
            # Filter, sort, and redraw rows in the bookings table
            filtered = filter_bookings(bookings, search_var.get())
            sorted_list = sort_bookings(filtered, sort_var.get())
            ui_state["displayed_bookings"] = sorted_list

            for item in booking_tree.get_children():
                booking_tree.delete(item)

            for b in sorted_list:
                time_slot = f"{minutes_to_hhmm(b.start_time)} - {minutes_to_hhmm(b.end_time)}"
                booking_tree.insert(
                    "", tk.END, values=(b.booking_id, b.room_id, b.student_id, b.student_name, b.date, time_slot, b.status.value)
                )
            return

        # Reset form inputs and switch back to Create mode
        if action == "CLEAR":
            ui_state["selected_booking_id"] = None
            selected_lbl_var.set("Mode: Create New Booking")
            
            if room_options:
                room_var.set(room_options[0])
            student_id_var.set("")
            student_name_var.set("")
            date_var.set("")
            start_var.set("")
            end_var.set("")
            booking_tree.selection_remove(booking_tree.selection())
            
            status_var.set("Form cleared. Ready to create a new reservation.")
            return

        # Extract form inputs, parse times, and call create_booking or update_booking
        if action in ("CREATE", "UPDATE"):
            try:
                raw_room = room_var.get().split(" - ")[0].strip()
                form_data = {
                    "room_id": raw_room,
                    "student_id": student_id_var.get(),
                    "student_name": student_name_var.get(),
                    "date": date_var.get(),
                    "start_time": hhmm_to_minutes(start_var.get()),
                    "end_time": hhmm_to_minutes(end_var.get()),
                }
            except ValueError as err:
                messagebox.showerror("Input Validation Error", str(err))
                status_var.set(f"Error: {err}")
                return

            if action == "CREATE":
                ok, msg = create_booking(rooms, bookings, form_data, BOOKINGS_FILE)
            else:
                target_id = ui_state["selected_booking_id"]
                if target_id is None:
                    messagebox.showwarning("No Selection", "Please select a booking from the table first to update.")
                    return
                ok, msg = update_booking(rooms, bookings, target_id, form_data, BOOKINGS_FILE)

            status_var.set(msg)
            if ok:
                messagebox.showinfo("Success", msg)
                handle_user_input("CLEAR")
                handle_user_input("REFRESH")
            else:
                messagebox.showwarning("Booking Conflict / Error", msg)

        # Prompt for confirmation and cancel the selected booking
        elif action == "CANCEL":
            target_id = ui_state["selected_booking_id"]
            if target_id is None:
                messagebox.showwarning("No Selection", "Please select a booking from the table to cancel.")
                return
            if messagebox.askyesno("Confirm Cancellation", f"Are you sure you want to cancel Booking #{target_id}?"):
                ok, msg = cancel_booking(bookings, target_id, BOOKINGS_FILE)
                status_var.set(msg)
                if ok:
                    handle_user_input("CLEAR")
                    handle_user_input("REFRESH")
                else:
                    messagebox.showwarning("Error", msg)

    # --- TABLE SELECTION CALLBACK ---
    # Populates the left form with data from the clicked table row and enters Edit mode.
    def on_row_select(_event):
        selected = booking_tree.selection()
        if not selected:
            return
        values = booking_tree.item(selected[0], "values")
        b_id = int(values[0])
        ui_state["selected_booking_id"] = b_id
        selected_lbl_var.set(f"Mode: Editing Booking #{b_id}")

        for opt in room_options:
            if opt.startswith(f"{values[1]} -"):
                room_var.set(opt)
                break
        student_id_var.set(values[2])
        student_name_var.set(values[3])
        date_var.set(values[4])
        times = values[5].split(" - ")
        start_var.set(times[0])
        end_var.set(times[1])
        status_var.set(f"Selected Booking #{b_id} ({values[6]}).")

    # --- EVENT BINDINGS & ACTION BUTTONS ---
    booking_tree.bind("<<TreeviewSelect>>", on_row_select)
    search_entry.bind("<KeyRelease>", lambda _e: handle_user_input("REFRESH"))
    sort_combo.bind("<<ComboboxSelected>>", lambda _e: handle_user_input("REFRESH"))

    ttk.Button(
        btn_frame, text="Create Booking",
        width=15, command=lambda: handle_user_input("CREATE")
    ).grid(row=0, column=0, padx=4, pady=4)

    ttk.Button(
        btn_frame, text="Update Selected",
        width=15, command=lambda: handle_user_input("UPDATE")
    ).grid(row=0, column=1, padx=4, pady=4)

    ttk.Button(
        btn_frame, text="Cancel Selected",
        width=15, command=lambda: handle_user_input("CANCEL")
    ).grid(row=1, column=0, padx=4, pady=4)

    ttk.Button(
        btn_frame, text="Clear / New Mode",
        width=15, command=lambda: handle_user_input("CLEAR")
    ).grid(row=1, column=1, padx=4, pady=4)

    # Initial population of the bookings table
    handle_user_input("REFRESH")

# --- APPLICATION ENTRY POINT ---
# Loads initial JSON data, launches the Tkinter event loop, and saves bookings on window close.
def main():
    rooms, bookings = load_data(ROOMS_FILE, BOOKINGS_FILE)
    root = tk.Tk()
    draw_ui(root, rooms, bookings)

    def on_closing():
        save_data(BOOKINGS_FILE, bookings)
        root.destroy()

    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.mainloop()


if __name__ == "__main__":
    main()
```

# File: models.py
```py
from enum import Enum

# --- ENUMERATION ---
# Defines the allowed states for a room reservation to prevent invalid status strings.
class BookingStatus(Enum):
    CONFIRMED = "CONFIRMED"
    CANCELLED = "CANCELLED"

# --- ROOM MODEL ---
# Represents a physical campus room and its attributes.
class Room:
    def __init__(self, room_id, room_name, capacity, room_type):
        self.room_id = room_id
        self.room_name = room_name
        self.capacity = capacity
        self.room_type = room_type

    # Converts the Room object into a dictionary for JSON serialization.
    def to_dict(self):
        return {
            'room_id': self.room_id,
            'room_name': self.room_name,
            'capacity': self.capacity,
            'room_type': self.room_type,
        }

    # Factory method to reconstruct a Room object from a parsed JSON dictionary.
    @classmethod
    def from_dict(cls, data):
        return cls(
            room_id = data['room_id'],
            room_name = data['room_name'],
            capacity = data['capacity'],
            room_type = data['room_type'],
        )

# --- BOOKING MODEL ---
# Represents a student's room reservation record.
class Booking:
    def __init__(self, booking_id, 
                 room_id, student_id, 
                 student_name, date, start_time, end_time, status):
        self.booking_id = booking_id
        self.room_id = room_id
        self.student_id = student_id
        self.student_name = student_name
        self.date = date
        self.start_time = start_time # Stored as minutes from midnight (e.g., 540 = 09:00)
        self.end_time = end_time
        self.status = status

    # Checks if a proposed time slot overlaps with this booking's time range.
    def overlaps_with(self, new_start_time, new_end_time):
        return self.start_time < new_end_time and self.end_time > new_start_time

    # Converts the Booking object into a dictionary, extracting the string value from the Enum status.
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

    # Factory method to reconstruct a Booking object from a JSON dictionary, converting status back to an Enum.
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
```

# File: storage_manager.py
```py
import json
from models import Booking, Room 

# --- DATA LOADING ---
# Reads rooms and bookings from JSON files and converts them into model objects.
# Returns empty lists safely if files are missing or contain corrupted JSON.
def load_data(room_file, bookings_file):
    rooms = []
    bookings = []

    # Load and deserialize room records
    try:
        with open(room_file, 'r', encoding="utf-8") as file:
            raw_list = json.load(file)
            for item_dict in raw_list:
                rooms.append(Room.from_dict(item_dict))
    except (FileNotFoundError, json.JSONDecodeError):
        rooms = []

    # Load and deserialize booking records
    try:
        with open(bookings_file, 'r', encoding="utf-8") as file:
            raw_list = json.load(file)
            for item_dict in raw_list:
                bookings.append(Booking.from_dict(item_dict))
    except (FileNotFoundError, json.JSONDecodeError):
        bookings = []
    
    return rooms, bookings

# --- DATA SAVING ---
# Serializes a list of Booking objects into dictionaries and writes them to a formatted JSON file.
def save_data(booking_file, bookings):
    data_to_save = [b.to_dict() for b in bookings]
    with open(booking_file, 'w', encoding = 'utf-8') as file:
        json.dump(data_to_save, file, indent = 4)
```

# File: bookings.json
```json
[
    {
        "booking_id": 1015,
        "room_id": "308",
        "student_id": "SWC00145",
        "student_name": "Nguyen Hoang Nam",
        "date": "2026-12-10",
        "start_time": 840,
        "end_time": 960,
        "status": "CONFIRMED"
    },
    {
        "booking_id": 1003,
        "room_id": "301",
        "student_id": "SWC00082",
        "student_name": "Le Ba Cao Minh",
        "date": "2026-12-05",
        "start_time": 540,
        "end_time": 660,
        "status": "CONFIRMED"
    },
    {
        "booking_id": 1019,
        "room_id": "304",
        "student_id": "SWC00210",
        "student_name": "Tran Minh Thu",
        "date": "2026-11-28",
        "start_time": 480,
        "end_time": 540,
        "status": "CANCELLED"
    },
    {
        "booking_id": 1007,
        "room_id": "304",
        "student_id": "SWC00304",
        "student_name": "Pham Gia Huy",
        "date": "2026-12-05",
        "start_time": 660,
        "end_time": 780,
        "status": "CONFIRMED"
    },
    {
        "booking_id": 1011,
        "room_id": "302",
        "student_id": "SWC00082",
        "student_name": "Le Ba Cao Minh",
        "date": "2026-12-02",
        "start_time": 780,
        "end_time": 900,
        "status": "CONFIRMED"
    },
    {
        "booking_id": 1001,
        "room_id": "307",
        "student_id": "SWC00419",
        "student_name": "Vo Khanh Linh",
        "date": "2026-12-08",
        "start_time": 540,
        "end_time": 600,
        "status": "CONFIRMED"
    },
    {
        "booking_id": 1018,
        "room_id": "303",
        "student_id": "SWC00145",
        "student_name": "Nguyen Hoang Nam",
        "date": "2026-12-05",
        "start_time": 900,
        "end_time": 1020,
        "status": "CONFIRMED"
    },
    {
        "booking_id": 1005,
        "room_id": "308",
        "student_id": "SWC00512",
        "student_name": "Dang Quoc Bao",
        "date": "2026-11-30",
        "start_time": 600,
        "end_time": 720,
        "status": "CANCELLED"
    },
    {
        "booking_id": 1014,
        "room_id": "301",
        "student_id": "SWC00210",
        "student_name": "Tran Minh Thu",
        "date": "2026-12-12",
        "start_time": 510,
        "end_time": 630,
        "status": "CANCELLED"
    },
    {
        "booking_id": 1009,
        "room_id": "304",
        "student_id": "SWC00678",
        "student_name": "Bui Thanh Truc",
        "date": "2026-12-02",
        "start_time": 540,
        "end_time": 660,
        "status": "CONFIRMED"
    },
    {
        "booking_id": 1020,
        "room_id": "302",
        "student_id": "SWC00304",
        "student_name": "Pham Gia Huy",
        "date": "2026-12-15",
        "start_time": 960,
        "end_time": 1080,
        "status": "CONFIRMED"
    },
    {
        "booking_id": 1002,
        "room_id": "306",
        "student_id": "SWC00082",
        "student_name": "Le Ba Cao Minh",
        "date": "2026-11-25",
        "start_time": 600,
        "end_time": 660,
        "status": "CANCELLED"
    },
    {
        "booking_id": 1012,
        "room_id": "303",
        "student_id": "SWC00789",
        "student_name": "Doan Nhat Quang",
        "date": "2026-12-08",
        "start_time": 720,
        "end_time": 840,
        "status": "CONFIRMED"
    },
    {
        "booking_id": 1006,
        "room_id": "307",
        "student_id": "SWC00512",
        "student_name": "Dang Quoc Bao",
        "date": "2026-12-05",
        "start_time": 480,
        "end_time": 540,
        "status": "CONFIRMED"
    },
    {
        "booking_id": 1017,
        "room_id": "304",
        "student_id": "SWC00419",
        "student_name": "Vo Khanh Linh",
        "date": "2026-12-02",
        "start_time": 660,
        "end_time": 780,
        "status": "CONFIRMED"
    },
    {
        "booking_id": 1004,
        "room_id": "308",
        "student_id": "SWC00678",
        "student_name": "Bui Thanh Truc",
        "date": "2026-12-12",
        "start_time": 840,
        "end_time": 960,
        "status": "CONFIRMED"
    },
    {
        "booking_id": 1013,
        "room_id": "304",
        "student_id": "SWC00801",
        "student_name": "Huynh Ngoc Anh",
        "date": "2026-12-10",
        "start_time": 540,
        "end_time": 660,
        "status": "CONFIRMED"
    },
    {
        "booking_id": 1008,
        "room_id": "302",
        "student_id": "SWC00789",
        "student_name": "Doan Nhat Quang",
        "date": "2026-11-28",
        "start_time": 900,
        "end_time": 1020,
        "status": "CONFIRMED"
    },
    {
        "booking_id": 1016,
        "room_id": "306",
        "student_id": "SWC00801",
        "student_name": "Huynh Ngoc Anh",
        "date": "2026-12-15",
        "start_time": 600,
        "end_time": 720,
        "status": "CANCELLED"
    },
    {
        "booking_id": 1010,
        "room_id": "307",
        "student_id": "SWC00145",
        "student_name": "Nguyen Hoang Nam",
        "date": "2026-11-30",
        "start_time": 780,
        "end_time": 840,
        "status": "CONFIRMED"
    },
    {
        "booking_id": 1021,
        "room_id": "301",
        "student_id": "SWC00082",
        "student_name": "Mon",
        "date": "2026-12-20",
        "start_time": 540,
        "end_time": 660,
        "status": "CONFIRMED"
    }
]
```

# File: rooms.json
```json
[
    {
        "room_id": "301",
        "room_name": "Truong Gia Binh",
        "capacity": 10,
        "room_type": {
            "category": "Lecture Room",
            "has_projector": true,
            "has_TV": true,
            "has_AC": true,
            "has_media_equipment": false,
            "has_window_for_sun_light": true

        }
    },
    {
        "room_id": "302",
        "room_name": "Bill Gates",
        "capacity": 30,
        "room_type": {
            "category": "Lecture Room",
            "has_projector": true,
            "has_TV": true,
            "has_AC": true,
            "has_media_equipment": false,
            "has_window_for_sun_light": true
        }
    },
    {
        "room_id": "303",
        "room_name": "Elon Musk",
        "capacity": 30,
        "room_type": {
            "category": "Lecture Room",
            "has_projector": true,
            "has_TV": true,
            "has_AC": true,
            "has_media_equipment": false,
            "has_window_for_sun_light": true
        }
    },
    {
        "room_id": "304",
        "room_name": "Media",
        "capacity": 20,
        "room_type": {
            "category": "Media Room",
            "has_projector": true,
            "has_TV": true,
            "has_AC": true,
            "has_media_equipment": true,
            "has_window_for_sun_light": false
        }
    },
    {
        "room_id": "306",
        "room_name": "Melbourne",
        "capacity": 20,
        "room_type": {
            "category": "Lecture Room",
            "has_projector": true,
            "has_TV": true,
            "has_AC": true,
            "has_media_equipment": false,
            "has_window_for_sun_light": false
        }
    },
    {
        "room_id": "307",
        "room_name": "Sydney",
        "capacity": 30,
        "room_type": {
            "category": "Lecture Room",
            "has_projector": true,
            "has_TV": true,
            "has_AC": true,
            "has_media_equipment": false,
            "has_window_for_sun_light": true
        }
    },
    {
        "room_id": "308",
        "room_name": "Community Room",
        "capacity": 50,
        "room_type": {
            "category": "Community Room",
            "has_projector": true,
            "has_TV": true,
            "has_AC": true,
            "has_media_equipment": false,
            "has_window_for_sun_light": false
        }
    }
]
```
