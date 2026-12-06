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