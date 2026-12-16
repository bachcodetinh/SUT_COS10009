# Total sales
# Design a program that asks the user to enter a store's sales for each day of the week.
# The amounts should be stored in a list. 
# Use a loop to calculate the total sales for the week and display the result

from enum import Enum

class DAYS_IN_WEEK (Enum):
    MONDAY = 1
    TUESDAY = 2
    WEDNESDAY = 3
    THURSDAY = 4
    FRIDAY = 5
    SATURDAY = 6
    SUNDAY = 7

    