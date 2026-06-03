
import random
counter = 5

def check_num(unum, cnum):
    global counter
    if unum == cnum:
        print("Correct guess") 
        return True
    elif unum < cnum:
        print(f"{unum} is lower")
        counter -= 1
        return False
    else:
        print(f"{unum} is higher")
        counter -= 1
        return False


def guess_Number():
    global counter
    while True:
        compNum = random.randint(1, 100)
        status = False
        while not status:
            userNum = int(input("Guess a number: "))
            if counter > 0:
                status = check_num(userNum, compNum)
            else:
                print("Your dont have any tries left")
                status = True
                break
        if status:
            again = input("Do you want to play again? (y/n)")
            counter = 5
            print(f"Initiated Guessing Game...")
            if again.lower() != "y":
                break

guess_Number()
