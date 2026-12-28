# 8. Name and Email Addresses

# Write a program that keeps names and email addresses 
# in a dictionary as key-value pairs. 

# The program should display a menu that lets the user 
# look up a person’s email address, 
# add a new name and email address, 
# change an existing email address, 
# and delete an existing name and email address. 

# The program should pickle the dictionary and save it 
# to a file when the user exits the program. 
# Each time the program starts, it should retrieve the dictionary 
# from the file and unpickle it.

# When testing this program, use fake names and email addresses.

import pickle
import os

# emails = {
#     "Liam Carter": "liam.carter@example.com",
#     "Olivia Bennett": "olivia.bennett@example.com",
#     "Noah Hayes": "noah.hayes@example.com",
#     "Emma Foster": "emma.foster@example.com",
#     "Oliver Brooks": "oliver.brooks@example.com",
#     "Ava Reynolds": "ava.reynolds@example.com",
#     "Elijah Powell": "elijah.powell@example.com",
#     "Sophia Jenkins": "sophia.jenkins@example.com",
#     "Lucas Perry": "lucas.perry@example.com",
#     "Isabella Butler": "isabella.butler@example.com",
#     "Mason Barnes": "mason.barnes@example.com",
#     "Mia Ross": "mia.ross@example.com",
#     "Logan Henderson": "logan.henderson@example.com",
#     "Charlotte Coleman": "charlotte.coleman@example.com",
#     "Ethan Simmons": "ethan.simmons@example.com",
#     "Amelia Patterson": "amelia.patterson@example.com",
#     "Aiden Jordan": "aiden.jordan@example.com",
#     "Harper Fisher": "harper.fisher@example.com",
#     "Jackson Bryant": "jackson.bryant@example.com",
#     "Evelyn Alexander": "evelyn.alexander@example.com",
#     "Sebastian Russell": "sebastian.russell@example.com",
#     "Abigail Griffin": "abigail.griffin@example.com",
#     "Jack Diaz": "jack.diaz@example.com",
#     "Emily Myers": "emily.myers@example.com",
#     "Owen Ford": "owen.ford@example.com",
#     "Elizabeth Hamilton": "elizabeth.hamilton@example.com",
#     "Theodore Graham": "theodore.graham@example.com",
#     "Mila Sullivan": "mila.sullivan@example.com",
#     "Samuel Wallace": "samuel.wallace@example.com",
#     "Ella Woods": "ella.woods@example.com",
#     "Jacob Cole": "jacob.cole@example.com",
#     "Avery West": "avery.west@example.com",
#     "Asher Jordan": "asher.jordan@example.com",
#     "Scarlett Owens": "scarlett.owens@example.com",
#     "Leo Harrison": "leo.harrison@example.com",
#     "Grace Gibson": "grace.gibson@example.com",
#     "Julian McDonald": "julian.mcdonald@example.com",
#     "Chloe Ellis": "chloe.ellis@example.com",
#     "Levi Stevens": "levi.stevens@example.com",
#     "Victoria Murray": "victoria.murray@example.com",
#     "Isaac Freeman": "isaac.freeman@example.com",
#     "Madison Wells": "madison.wells@example.com",
#     "Gabriel Webb": "gabriel.webb@example.com",
#     "Luna Simpson": "luna.simpson@example.com",
#     "Caleb Porter": "caleb.porter@example.com",
#     "Zoey Hunter": "zoey.hunter@example.com",
#     "Ryan Hicks": "ryan.hicks@example.com",
#     "Penelope Crawford": "penelope.crawford@example.com",
#     "Nathan Henry": "nathan.henry@example.com",
#     "Layla Boyd": "layla.boyd@example.com"
# }

MENU = {
    1 : "Look up a person's email address",
    2 : "Add a new name and email address",
    3 : "Change an existing email address",
    4 : "Delete an existing name and email address",
    5 : "Exit the program"
}

def SelectMenu(menu :dict) -> None:
    print("Email main menu: \n")
    for i in menu:
        print(i, MENU[i])
    opt = int(input("Please choose an option (1-5): "))
    return opt

def Cont() -> str:
    return input("\nDo you want to continue this function (y/n): ")

def OpenFile(file :str) -> dict:
    with open(file, 'rb') as inputfile:
        mail = pickle.load(inputfile)
    return mail

def CloseFile(email :dict, file: str) -> None:
    with open(file, 'wb') as outputfile:
        pickle.dump(email,outputfile)

def MenuFunction(opt :int, mail :dict) -> None:
        match opt:
            case 1:
                LookUp(mail)
                return True
            case 2: 
                Add(mail)
                return True
            case 3:
                Change(mail)
                return True
            case 4:
                Delete(mail)
                return True
            case 5:
                return False

def LookUp(mail :dict):
    cont = "y"
    while cont.lower() != "n":
        name = input("\nEnter a name: ")
        if name in mail:
            print(f"{name}'s email is {mail[name]}")
            cont = Cont()
        else:
            print(f"{name} is not in the email list")
            cont = Cont()

def Add(mail :dict):
    cont = "y"
    while cont.lower() != "n":
        name = input("\nEnter a name: ")
        mail[name] = input("Enter email: ")
        cont = Cont()

def Change(mail :dict):
    cont = "y"
    while cont.lower() != "n":
        name = input("\nEnter the name that you want to change their's email: ")
        if name in mail:
            new_mail = input("\nEnter new email: ")
            mail[name] = new_mail
            cont = Cont()
        else:
            print(f"{name} is not in the email list")
            cont = Cont()

def Delete(mail :dict):
    cont = "y"
    while cont.lower() != "n":
        name = input("\nEnter the name that you want to delete: ")
        if name in mail:
            del mail[name] 
            cont = Cont()
        else:
            print(f"{name} is not in the email list")
            cont = Cont()

def main():
    file = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'name_email.txt')
    mail_dict = OpenFile(file)
    cont = True
    while cont == True: 
        opt = SelectMenu(MENU)
        print(f"\nYou chose: {MENU[opt]}")
        cont = MenuFunction(opt, mail_dict)
    print("\nGoodbye!")
    CloseFile(mail_dict, file)

if __name__ == "__main__":
    main()
