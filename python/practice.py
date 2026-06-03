"""squares = [value**2 for value in range(1,11)]
print(squares)

buffet = ("Rice","Dal","Fries","Mutton","Desert")

for food in buffet:
    print(food.title())

print("-----------------------------------------")
buffet = ("Naan","Tadka","Biriyani","Mutton","Desert")

for food in buffet:
    print(food.title())
    
car = 'subaru'
print("Is car == 'subaru'? I predict True.")
print(car == 'subaru')
print("\nIs car == 'audi'? I predict False.")
print(car == 'audi')"""

students = {
    "Deep" : {
        "age" : 40, 
        "marks" : 90
        },
    "Pi"   : {
        "age" : 20, 
        "marks" : 89
        }
}

for names, dict in students.items():
    print(names)
    for det, val in dict.items():
        print(det,"->", val)