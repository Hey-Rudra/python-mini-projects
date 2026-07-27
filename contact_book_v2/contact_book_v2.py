# Contact Book v2 — a program that remembers contacts even after you close it.

# And I want you to build it with me step by step, not copy-paste a giant solution.



contacts = {

}

open("contacts.txt", "a").close()

with open("contacts.txt", "r") as file:

    for line in file:
        line = line.strip()
        name, phone = line.split(":")
        contacts[name] = phone


def save_contacts():
    file = open("contacts.txt","w") 
    for name, phn_no in contacts.items():
        file.write(f"{name}:{phn_no}\n")
    file.close()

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
        if name in contacts:
            print("Contact already exists. Number updated.")
        else:
            print("New contact added.")

        contacts[name] = phn_no
        save_contacts()
    elif choice == 2:
        name = input("Enter the name: ")
        phone = contacts.get(name)
        if phone == None:
            print("No contact found")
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
            save_contacts()
            print("Contact deleted")
        else:
            print("Contact not found")
    elif choice == 5:
        print("Good bye!")
        break
    else:
        print("Something went wrong")

   
        