#To add new contacts
contacts=[]
def add_new_contact():
    name=input("Enter your name:")
    phno=input("Enter your phone number:")
#to check whether the number is valid or not
    while True:
        if phno.isdigit():
            break
        else:
            print("Invalid phonenumber try again!")         

#To check whether the email is valid or not
    while True:
        email=input("Enter your Email:")
        if not "@" in email:
            print("Invalid gmail!Try again")
        else:
            break

#creating the dictonary to save the details
    contact={"name":name,"phoneno":phno,"email":email}
    contacts.append(contact)
    print('Successfully Added!')

#To view all contacts    
def view_all_contacts():
    if len(contacts)==0:
        print("No contacts is added!")
    else:
        print("\n -------all contacts---------")
        for contact in contacts:
            print("name:",contact["name"])
            print("phoneno:",contact["phoneno"])
            print("email:",contact["email"])
            print("\n----------Thats All-------")

#The main menu
def main_menu():
    while True:
        print("------welcome,How can I help you?")
        print("1.Add a new contact")
        print("2.View all contacts")
        print("3.exit")
    
        c=input("Enter your choice:")

#calling the functions
        if (c=="1"):
            add_new_contact()
        elif(c=="2"):
            view_all_contacts()
        elif(c=="3"):
            print("Thank you! Have a nice day!")
            break
        else:
            print("Invalide choice,try again \n")
#calling the mainfuncion
main_menu()