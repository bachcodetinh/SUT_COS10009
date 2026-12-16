# Lottery Number Generator
# Design a program that generates a seven-digit lottery number. 
# The program should generate seven random numbers, 
# each in the range of 0 through 9, and assign each number to a list element. 
# Then write another loop that displays the contents of the list.
import random

def gen_num() -> list[int]:
    num = [] 
    for i in range(7):
        num.append(random.randint(0,9))
    return num

def display_num(num: list[int]) -> None:
    for i in num:
        print(i, end = '')

def main():
    display_num(gen_num())

if __name__ == '__main__':
    main()