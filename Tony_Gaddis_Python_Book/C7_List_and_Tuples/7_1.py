# Total sales
# Design a program that asks the user to enter a store's sales for each day of the week.
# The amounts should be stored in a list. 
# Use a loop to calculate the total sales for the week and display the result

from enum import Enum

DAYS_IN_WEEK = {
    '1' : 'MONDAY',
    '2' : 'TUESDAY',
    '3' : 'WEDNESDAY',
    '4' : 'THURSDAY',
    '5' : 'FRIDAY',
    '6' : 'SATURDAY',
    '7' : 'SUNDAY'
}

def get_sales() -> list:
    sales = []
    for d in range(7):
        day_sale = int(input(f"Enter the total sale for {DAYS_IN_WEEK[f'{d+1}']}: "))
        sales.append(day_sale)
    return sales

def total_sales(sales: list[int]) -> int:
    total = 0 
    for s in sales:
        total += s
    return total

def main():
    sales = get_sales()
    print(f"Your week's total sales is {total_sales(sales)}")

if __name__ == '__main__':
    main()