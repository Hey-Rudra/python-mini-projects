# Contact Book

# You'll be able to:

# 1. Add Contact
# 2. Search Contact
# 3. Show All Contacts
# 4. Delete Contact
# 5. Exit

contacts = {

}

while True:
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Show All Contacts")
    print("4. Delete Contact")
    print("5. Exit")
    choice = int(input("Enter ur choice : "))

    if choice == 1:
        name = input("Enter name : " )
        phn_no = input("Enter the number : ")
        contacts[name] = phn_no
        print("Contact added .")
    elif choice == 2:
        name = input("Enter the name: ")
        phone = contacts.get(name)
        if phone == None:
            print("Not found")
        else:
            print(phone)
    elif choice == 3:
        if not contacts:
            print("Not found")
        else:
            for name,phn_no in contacts.items():
                print(name, ":" , phn_no)
    elif choice == 4:
        name = input("Enter the name : ")
        if name in contacts:
            del contacts[name]
            print("Contact deleted")
        else:
            print("Contact not found")
    elif choice == 5:
        print("Good bye!")
        break
    else:
        print("Something went wrong")
        