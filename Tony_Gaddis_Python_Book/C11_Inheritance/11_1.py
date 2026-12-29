# 1. Employee and ProductionWorker Classes

# Write an Employee class that keeps data attributes for 
# the following pieces of information:

# ⚬ Employee name
# ⚬ Employee number

# Next, write a class named ProductionWorker that is a 
# subclass of the Employee class. The ProductionWorker 
# class should keep data attributes for the following 
# information:

# ⚬ Shift number (an integer, such as 1, 2, or 3)
# ⚬ Hourly pay rate

# The workday is divided into two shifts: day and night. 
# The shift attribute will hold an integer value 
# representing the shift that the employee works. 
# The day shift is shift 1 and the night shift is shift 2. 
# Write the appropriate accessor and mutator methods for 
# each class.

# Once you have written the classes, write a program that 
# creates an object of the ProductionWorker class and 
# prompts the user to enter data for each of the object’s 
# data attributes. Store the data in the object, then use 
# the object’s accessor methods to retrieve it and display 
# it on the screen.

class Employee:
    def __init__(self, name, number :int):
        self._name = name
        self._number = number

    def SetName(self, name):
        self._name = name
    def SetNumber(self, number):
        self._number = number
    def GetName(self):
        return self._name
    def GetNumber(self):
        return self._number

    def __str__(self):
        return (
            f"The employee's name is: {self._name}\n"
            f"The employee's number is: {self._number}\n"
        )

class ProductionWorker(Employee):
    def __init__(self, name, number, shift :int, rate :int):
        Employee.__init__(self, name, number)
        self._shift = shift
        self._rate = rate

    def SetShift(self, shift :int):
        self._shift = shift
    def SetRate(self, rate :int):
        self._rate = rate
    def GetShift(self):
        if self._shift == 1:
            return f"The employee's shift is Day-shift"
        elif self._shift == 2:
            return f"The employee's shift is Night-shift"
        else:
            return f"This shift does not exist"
    def GetRate(self):
        return self._rate
    
    def __str__(self):
        return (
            f"{super().__str__()}"
            f"{self.GetShift()}\n"
            f"The employee's hour rate is: {self._rate}\n"
        )

def ShowInfo(employee):
    if isinstance(employee, Employee):
        print(employee)
    else:
        print("That is not an Employee object.")

def main():
    name = input("Please enter the employee's name: ")
    num = int(input("Please enter the employee's number: "))
    shift = int(input("Please enter the employee's shift (1/2): "))
    rate = int(input("Please enter the employee's hour rate ($): "))
    Prod_Worker = ProductionWorker(name, num, shift, rate)
    ShowInfo(Prod_Worker)

if __name__ == "__main__":
    main()
