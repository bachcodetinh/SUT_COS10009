# Number Analysis Pr 4. Number Analysis Programogram
# Design a program that asks the user to enter a series of 20 numbers. 
# The program should store the numbers in a list then display the following data:
# The lowest number in the list
# The highest number in the list
# The total of the numbers in the list
# The average of the numbers in the list

def main():
    nums = []
    for i in range(20):
        nums.append(int(input(f"Please enter No.{i+1} number: ")))
    print(f"The lowest number is {min(nums)}")
    print(f"The highest number is {max(nums)}")
    print(f"The total of the numbers in the list is {sum(nums)}")
    print(f"The average of the numbers in the list is {sum(nums)/20}")

main()