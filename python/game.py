students =[]

def student_record():
    global students
    while True:
        print("__________________________")
        print("\n| Add student name: 1.   |")
        print("|. View student list: 2  |")
        print("|. Remove duplicates: 3. |")
        print("|  Search student: 4.    |")
        print("|. Exit: 5               |")
        print("-------------------------")
        
        while True:
            try:
                input_choice = int(input(f"Enter your choice: "))
                break
            except:
                print(f"Invalid entry. Try again.")
                
        
        if(input_choice == 1):
            student_name = input("Enter student name: ")
            checknum = any(char.isdigit() for char in student_name)
            if checknum or student_name == "" or ' ' in student_name:
                print(f"?Invalid entry 🚫")
            else:
                students.append(student_name)
                print("Student name added. ✅")
                
        elif input_choice == 2:
            print("Showing the list of the students 📋")
            for n in students:
                print(n)
        
        elif input_choice == 3:
            students = list(set(students))
            print(f"Duplicates removed! 👥 ❌")
            
        elif input_choice == 4:
            search = input(f"Enter name of the student: ")
            if search in students:
                print(f"Student found ✅")
            else:
                print(f"Student name is not present in the list. ❌")
            
        elif input_choice == 5:
            print(f"Exiting the session 🚪")
            break
        else:
            print(f"Invalid choice 🚫")
    
            
student_record()