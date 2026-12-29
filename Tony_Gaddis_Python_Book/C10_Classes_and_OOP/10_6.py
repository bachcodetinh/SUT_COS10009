# 6. Patient Charges

# Write a class named Patient that has attributes for the 
# following data:

# ⚬ First name, middle name, and last name
# ⚬ Address, city, state, and ZIP code
# ⚬ Phone number
# ⚬ Name and phone number of emergency contact

# The Patient class’s __init__ method should accept an 
# argument for each attribute. 
# The Patient class should also have accessor and mutator 
# methods for each attribute.

# Next, write a class named Procedure that represents a 
# medical procedure that has been performed on a patient. 
# The Procedure class should have attributes for the 
# following data:

# ⚬ Name of the procedure
# ⚬ Date of the procedure
# ⚬ Name of the practitioner who performed the procedure
# ⚬ Charges for the procedure

# The Procedure class’s __init__ method should accept an 
# argument for each attribute. 
# The Procedure class should also have accessor and mutator 
# methods for each attribute.

# Next, write a program that creates an instance of the 
# Patient class, initialized with sample data. 
# Then, create three instances of the Procedure class, 
# initialized with the following data:

# # Procedure #1:	
# Procedure name: Physical Exam
# Date: Today’s date
# Practitioner: Dr. Irvine
# Charge: 250.00

# # Procedure #2:	
# Procedure name: X-ray
# Date: Today’s date
# Practitioner: Dr. Jamison
# Charge: 500.00

# # Procedure #3:
# Procedure name: Blood test 	
# Date: Today’s date	
# Practitioner: Dr. Smith
# Charge: 200.00

# The program should display the patient’s information, 
# information about all three of the procedures, 
# and the total charges of the three procedures.

class Patient:
    def __init__(
            self, 
            FirstName, 
            MiddleName, 
            LastName, 
            Adress, 
            City, 
            State, 
            ZIPCode, 
            PhoneNumber, 
            EmergencyName, 
            EmergencyPhoneNumber):
        self.__FirstName = FirstName
        self.__MiddleName = MiddleName
        self.__LastName = LastName
        self.__Adress = Adress
        self.__City = City
        self.__State = State
        self.__ZIPCode = ZIPCode
        self.__PhoneNumber = PhoneNumber
        self.__EmergencyName = EmergencyName
        self.__EmergencyPhoneNumber = EmergencyPhoneNumber

    def SetFirstName(self, name):
        self.__FirstName = name
    def SetMiddleName(self, name):
        self.__MiddleName = name
    def SetLastName(self, name):
        self.__LastName = name
    def SetAddress(self, address):
        self.__Adress = address
    def SetCity(self, city):
        self.__City = city
    def SetState(self, state):
        self.__State = state
    def SetZIPCode(self, code):
        self.__ZIPCode = code
    def SetPhone(self, phone):
        self.__PhoneNumber = phone
    def SetEmName(self, emname):
        self.__EmergencyName = emname
    def SetEmPhone(self, emphone):
        self.__EmergencyPhoneNumber = emphone

    def GetFirstName(self):
        return self.__FirstName
    def GetMiddleName(self):
        return self.__MiddleName
    def GetLastName(self):
        return self.__LastName
    def GetAddress(self):
        return self.__Adress
    def GetCity(self):
        return self.__City
    def GetState(self):
        return self.__State
    def GetZIPCode(self):
        return self.__ZIPCode
    def GetPhone(self):
        return self.__PhoneNumber
    def GetEmName(self):
        return self.__EmergencyName
    def GetEmPhone(self):
        return self.__EmergencyPhoneNumber

class Procedure:
    def __init__(
            self,
            name,
            date,
            practitioner,
            charge):
        self.__Name = name
        self.__Date = date
        self.__Practitioner = practitioner
        self.__Charge = charge

    def SetName(self, name):
        self.__Name = name
    def SetDate(self, date):
        self.__Date = date
    def SetPractitioner(self, practitioner):
        self.__Practitioner = practitioner
    def SetCharge(self, charge):
        self.__Charge = charge

    def GetName(self):
        return self.__Name
    def GetDate(self):
        return self.__Date 
    def GetPractitioner(self):
        return self.__Practitioner 
    def GetCharge(self):
        return self.__Charge 

def main():
    patient1 = Patient(
        "Mon",
        "Ba",
        "Le",
        "Cay Tram",
        "Sai Gon",
        "Mien Nam",
        "70000",
        "01234325829",
        "Kieu My",
        "09183471234")

    procedure1 = Procedure("Physical Exam", "December 29 2026", "Dr. Irvine", 250)
    procedure2 = Procedure("X-ray", "December 29 2026", "Dr. Jamison", 500)
    procedure3 = Procedure("Blood test 	", "December 29 2026", "Dr. Smith", 200)
    
    print(patient1.GetFirstName())
    print(patient1.GetMiddleName())
    print(patient1.GetLastName())
    print(patient1.GetAddress())
    print(patient1.GetCity())
    print(patient1.GetState())
    print(patient1.GetZIPCode())
    print(patient1.GetPhone())
    print(patient1.GetEmName())
    print(patient1.GetEmPhone())
    print()

    print(procedure1.GetName())
    print(procedure1.GetDate())
    print(procedure1.GetPractitioner())
    print(procedure1.GetCharge())
    print()
    print(procedure2.GetName())
    print(procedure2.GetDate())
    print(procedure2.GetPractitioner())
    print(procedure2.GetCharge())
    print()
    print(procedure3.GetName())
    print(procedure3.GetDate())
    print(procedure3.GetPractitioner())
    print(procedure3.GetCharge())


    print(f"The total charges of three procedures is {procedure1.GetCharge()+procedure2.GetCharge()+procedure3.GetCharge()}")

if __name__ == "__main__":
    main()