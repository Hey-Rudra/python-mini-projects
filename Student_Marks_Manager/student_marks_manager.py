# ------ Student Marks Manager ------

# 1. Add Marks
# 2. Show Marks
# 3. show highest mark
# 4. show avg
# 5. Remove the Last Mark
# 6. Exit

marks = []
while True:
    print("1 . add marks")
    print("2 . show marks")
    print("3 . show highest mark")
    print("4 . show avg")
    print("5 . remove the last mark")
    print("6 . exit")
    choice = int(input("Enter ur choice - "))

    if choice == 1:
        a = int(input("Enter ur marks : "))
        marks.append(a)
    elif choice == 2:
        print(marks)
    elif choice == 3:
        if len(marks) == 0:
            print("No marks available.")
        else:
            print(max(marks))
    elif choice == 4:
        if len(marks) == 0:
            print("No marks available.")
        else:    
            print(sum(marks) / len(marks))
    elif choice == 5:
        if not marks:
            print("No marks available.")
        else:
            marks.pop()
            print(marks)    
    elif choice == 6:
        print("Goodbye!")
        break
    else:
        print("Something went wrong")