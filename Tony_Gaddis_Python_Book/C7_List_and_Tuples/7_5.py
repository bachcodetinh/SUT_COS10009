# Charge Account Validation
# charge_accounts.txt file has a list of a company’s valid charge account numbers. 
# Each account number is a seven-digit number, such as 5658845.

# Write a program that reads the contents of the file into a list. 
# The program should then ask the user to enter a charge account number. 
# The program should determine whether the number is valid by searching for it in the list. 

# If the number is in the list, 
# the program should display a message indicating the number is valid. 

# If the number is not in the list, 
# the program should display a message indicating the number is invalid.

def read_file(filename: str) -> list[int]:
    account_numbers = []
    with open(f"{filename}.txt") as file:
        num = file.readline()
        while num != '':
            account_numbers.append(int(num))
            num = file.readline()
    return account_numbers

def check_num_in_list(num: int,num_list: list[int]) -> None:
    if num in num_list:
        print(f"The {num} number is valid!")
    else:
        print(f"The {num} number is invalid!")

def main():
    file_name = 'charge_accounts'
    numbers = read_file(file_name)
    num = int(input("Please enter a charge account number: "))
    check_num_in_list(num, numbers)

if __name__ == '__main__':
    main()