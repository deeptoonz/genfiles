member = {
    "deep" : 111166555,
    "amy" : 111156783,
    "baakroo": 111146723
}
while True:
    print("\nSearch user: 1")
    print("Exit: 2")
    try:
         query = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter numbers only.")
        continue
    if(query not in [1,2]):
        print("Invalid entry!")
    elif(query == 1):
        name = input("Enter name: ").lower()
        if name in member:
            print(member.get(name))
        else:
            print("Member not found.")
            
    elif(query == 2):
        print("Exiting session.")
        break
    
