# High Distinction Custom Program Design: Campus Room Booking System

**Student Name:** Lê Bá Cao Minh  
**Student ID:** SWC00082  
**Unit:** COS10009 – Introduction to Programming  
**Target Grade:** High Distinction (HD)

---

## 1. Summary of Program & Architectural Goals

This program is a **Campus Room Booking User Interface** designed for **Student HQ** to manage room reservations, visualize schedules, and prevent double-bookings across campus facilities. Student HQ staff and students can view all available rooms—along with their capacities, room types, and real-time availability—and submit new booking requests by selecting a room, date, and start/end time slot. 

Before confirming or modifying any reservation, the system automatically inspects existing `CONFIRMED` bookings for the target room and date to detect overlapping time intervals, immediately alerting the user and blocking conflicts. Users can also search/filter bookings by Student ID, Room ID, or Date, sort reservations chronologically or by ID, modify existing booking time slots, and cancel reservations to release time slots. All room configurations and booking entries are stored persistently in local JSON/CSV files so schedules remain intact between sessions.

### High Distinction (HD) Design Principles Applied
To satisfy the **COS10009 High Distinction criteria** (good code quality, appropriate use of abstraction, modular decomposition, and algorithmic efficiency), this design expands upon the core functional requirements with three architectural enhancements:
1. **Multi-Layered Abstraction & Modularisation:** Rather than placing all logic in a single procedural script, the program is decomposed into four distinct modules with strict separation of concerns (`models.py`, `storage_manager.py`, `booking_service.py`, and `main_ui.py`), avoiding global variables entirely.
2. **Object-Oriented Encapsulation (Custom Data Types):** `Room` and `Booking` are implemented as Python classes with encapsulated helper methods (e.g., `Booking.overlaps_with()`), paired with `Enum` for strict state management (`BookingStatus`).
3. **Algorithmic Integration ($O(n \log n)$ Sorting & $O(\log n)$ Searching):** Instead of relying solely on linear scans, the system implements **Merge Sort** to order bookings and **Binary Search** to retrieve bookings by `booking_id` efficiently.

---

## 2. Required Data Types (Data Dictionary)

### Table 1: `Room` Class (Custom Record / Object)
Represents a physical room on campus.
*Note: Updated from the initial draft to explicitly include `capacity` and standardize `room_type`.*

| Field Name | Data Type | Basic / Complex | Notes & Format |
| :--- | :--- | :--- | :--- |
| `room_id` | `string` | Basic | Unique identifier for each room (e.g., `"A301"`, `"LAB-02"`). |
| `room_name` | `string` | Basic | Human-readable display name (e.g., `"Innovation Lab 2"`). |
| `capacity` | `integer` | Basic | Maximum number of occupants allowed in the room (e.g., `30`). |
| `room_type` | `dict` | Complex | Dictionary defining room category and equipment metadata.<br>**Schema:** `{"category": str, "has_projector": bool, "is_lab": bool}`<br>**Example:** `{"category": "Computer Lab", "has_projector": True, "is_lab": True}` |

### Table 2: `BookingStatus` (Enumeration)
Defines the lifecycle states of a reservation to prevent invalid string states.

| Enum Member | Underlying Value | Notes |
| :--- | :--- | :--- |
| `BookingStatus.CONFIRMED` | `"CONFIRMED"` | Active reservation that blocks the room during its assigned date and time slot. |
| `BookingStatus.CANCELLED` | `"CANCELLED"` | Voided reservation; retained for audit history but ignored during conflict checks so the slot becomes available again. |

### Table 3: `Booking` Class (Custom Record / Object)
Represents an individual room reservation transaction.

| Field Name | Data Type | Basic / Complex | Notes & Format |
| :--- | :--- | :--- | :--- |
| `booking_id` | `integer` | Basic | Unique auto-incremented identifier assigned to each reservation (e.g., `1001`). |
| `room_id` | `string` | Basic | Foreign reference linking the booking to a valid `Room.room_id`. |
| `student_id` | `string` | Basic | University ID of the student reserving the room (e.g., `"SWC00082"`). |
| `student_name` | `string` | Basic | Full name of the student making the reservation. |
| `date` | `string` | Basic | Scheduled date of the reservation in ISO format `"YYYY-MM-DD"`. |
| `start_time` | `integer` | Basic | Start time stored in 24-hour minutes from midnight (e.g., `840` for `14:00`) for $O(1)$ integer overlap comparison. |
| `end_time` | `integer` | Basic | End time stored in 24-hour minutes from midnight (e.g., `960` for `16:00`). |
| `status` | `BookingStatus` | Complex | Enumeration tracking whether the booking is `CONFIRMED` or `CANCELLED`. |

---

## 3. Modular Architecture & Abstraction Layers

To ensure each module performs **one specific task**, can be tested independently via a **Test Harness**, and maintains zero reliance on global state, the codebase is structured into four files:

1. **`models.py` (Data Abstraction Layer):** Defines `BookingStatus`, `Room`, and `Booking` classes, including internal methods such as `overlaps_with(date, start_time, end_time)` and `to_dict()` / `from_dict()` for serialization.
2. **`storage_manager.py` (Persistence Layer):** Handles file I/O (`load_data`, `save_data`) with defensive error handling (e.g., missing files, corrupted JSON/CSV entries).
3. **`booking_service.py` (Business Logic & Algorithms Layer):** Contains core scheduling rules, conflict detection, CRUD operations (`create_booking`, `update_booking`, `cancel_booking`), **Merge Sort**, and **Binary Search**.
4. **`main_ui.py` (Presentation Layer):** Manages the graphical user interface (`pygame` or `tkinter`), rendering components (`draw_ui`) and routing user events (`handle_user_input`).

---

## 4. Overview of Program Structure (Functions & Procedures)

### Core Entry & Persistence Functions
* **`main()`** *(in `main_ui.py`)*: Initializes the GUI application window, calls `load_data()` to populate `rooms` and `bookings` lists in local scope, executes the main event loop, and triggers `save_data()` upon exit.
* **`load_data(rooms_file, bookings_file)`** *(in `storage_manager.py`)*: Reads saved room configurations and existing booking records from local storage files, validates field types defensively, and returns `(rooms_list, bookings_list)`.
* **`save_data(bookings_file, bookings)`** *(in `storage_manager.py`)*: Serializes and writes the current list of `Booking` objects back to persistent storage whenever a reservation is created, modified, or cancelled.

### Presentation & Event Routing Functions
* **`draw_ui(rooms, bookings, status_message)`** *(in `main_ui.py`)*: Renders the graphical interface, including the room directory (with capacity & equipment tags), booking input form, active bookings table, search/sort controls, and feedback banner.
* **`handle_user_input(rooms, bookings)`** *(in `main_ui.py`)*: Captures button clicks, dropdown selections, and text field entries from the UI, routing actions to `create_booking()`, `update_booking()`, `cancel_booking()`, `filter_bookings()`, or `sort_bookings()`.

### Business Logic & Algorithmic Functions *(in `booking_service.py`)*
* **`has_conflict(bookings, room_id, date, start_time, end_time, ignore_booking_id=None)`**: Iterates through all `BookingStatus.CONFIRMED` bookings matching `room_id` and `date` (excluding `ignore_booking_id` when modifying an existing booking) to check interval overlap:
  $$\text{new\_start} < \text{existing\_end} \quad \land \quad \text{new\_end} > \text{existing\_start}$$
  Returns `True` if a conflict exists, `False` otherwise.
* **`create_booking(rooms, bookings, form_data)`**: Validates user inputs (verifies `room_id` exists in `rooms`, ensures non-empty student details, valid date format, and `0 <= start_time < end_time <= 1440`), calls `has_conflict()`, appends a new `Booking` object with an auto-incremented `booking_id`, and calls `save_data()`.
* **`update_booking(rooms, bookings, booking_id, new_form_data)`**: *(Added to fulfill the modification requirement in Section 1)*. Locates an active booking using `binary_search_booking()`, validates the updated date/time inputs, verifies no conflict occurs via `has_conflict(..., ignore_booking_id=booking_id)`, updates the record in place, and calls `save_data()`.
* **`cancel_booking(bookings, booking_id)`**: Uses `binary_search_booking()` to locate a reservation by `booking_id`, updates its status to `BookingStatus.CANCELLED`, releases the time slot, and calls `save_data()`.
* **`filter_bookings(bookings, query)`**: Filters and returns matching `Booking` records based on a selected `date`, `room_id`, or `student_id` for quick lookup at Student HQ.
* **`sort_bookings(bookings, sort_key)`** *(HD Algorithmic Requirement)*: Implements a recursive **Merge Sort** ($O(n \log n)$ time complexity) to sort the booking list by `booking_id`, `date`, or `start_time` without mutating the original list unexpectedly.
* **`binary_search_booking(sorted_bookings, target_booking_id)`** *(HD Algorithmic Requirement)*: Performs an iterative **Binary Search** ($O(\log n)$ time complexity) on bookings sorted by `booking_id` to retrieve a specific `Booking` object (or `None` if not found).

---

## 5. Hierarchy Chart (Structure Chart)

The diagram below illustrates the top-down functional decomposition and calling hierarchy of the upgraded system:

```text
                                      [ main() ]
                                          │
          ┌───────────────────────────────┼───────────────────────────────┐
          ▼                               ▼                               ▼
   [ load_data() ]                  [ draw_ui() ]               [ handle_user_input() ]
                                                                          │
          ┌───────────────────────┬───────────────────────┬───────────────┴───────┐
          ▼                       ▼                       ▼                       ▼
 [ create_booking() ]    [ update_booking() ]    [ cancel_booking() ]    [ filter_bookings() ]
          │                       │                       │                       │
    ┌─────┴─────┐           ┌─────┴─────┐                 │                       ▼
    ▼           ▼           ▼           ▼                 ▼              [ sort_bookings() ]
[has_conflict] [save_data] [has_conflict] [binary_search_booking()]
                            │           │
                            ▼           ▼
                    [binary_search] [save_data]
```

---

## 6. Dynamic Behaviour & Validation Workflow

To ensure system reliability (defensive programming vs. input validation), every state-changing operation follows a strict execution pipeline:
1. **Input Boundary Validation:** Before invoking business logic, `create_booking()` and `update_booking()` verify that `start_time < end_time`, strings are stripped of leading/trailing whitespace, and `room_id` maps to a valid `Room` instance.
2. **Conflict Guard:** Even if inputs are syntactically valid, `has_conflict()` acts as an invariant guard. If a collision is detected, the state mutation is aborted and an explanatory error message is passed back to `draw_ui()` via `status_message`.
3. **Atomic Persistence:** `save_data()` is only invoked after a booking list mutation succeeds, preventing corrupted or partial state writes.

---

## 7. Verification & Test Harness Strategy (COS10009 Standard)

Following unit testing best practices, standalone **Test Harnesses** (`test_booking_service.py`) will be created prior to UI integration to test `has_conflict()`, `sort_bookings()`, and `binary_search_booking()` using the **0, 1, and 3+ elements rule**:
* **Boundary Conflict Tests:** Adjacent bookings (e.g., `09:00–10:00` and `10:00–11:00`) must return `has_conflict() == False`, whereas overlapping intervals (`09:30–10:30`) must return `True`.
* **Cancelled Slot Reuse:** A `CANCELLED` booking in the exact same time slot must return `has_conflict() == False`.
* **Algorithmic Edge Cases:** Testing `sort_bookings()` and `binary_search_booking()` on an empty list (`0` items), single-item list (`1` item), and unsorted multi-item list (`3+` items), including searching for non-existent IDs.