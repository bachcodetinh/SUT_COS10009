# Date Printer
# Write a program that reads a string from the user 
# containing a date in the form mm/dd/yyyy . 
# It should print the date in the format March 12, 2018.
Month = {
    1 : 'January',
    2 : 'February',
    3 : 'March',
    4 : 'April',
    5 : 'May',
    6 : 'June',
    7 : 'July',
    8 : 'August',
    9 : 'September',
    10 : 'October',
    11 : 'November',
    12 : 'December'
}

def main():
    date = input("Please enter a date: ")
    date_list = date.split('/')
    print(f"Your date is: {Month[int(date_list[0])]} {date_list[1]}, {date_list[2]}")

if __name__ == "__main__":
    main()