#Name: Tim Y
#Assignment: Numerology Classes
#1. I enjoyed shortening the code with functions
#2. I struggled with the Personality function and the Soul function.
#Classes could be used for the password validator. Functions can be encapsulated from the main file
#Share 2 things you learned:
#1. How to use classes and import them into other programs.
#2. How to reuse functions within a class
import Numerology

def main():
    while True:
        sNameTY = input("Enter your name: ").strip() #user input name
        if sNameTY:
            break
        print("Enter a valid name")
    while True: #cleans up the date
        sDOBTY = input("Enter your date of birth: ").strip().replace("-", "").replace("/", "")
        if len(sDOBTY) == 8 and sDOBTY.isdigit():
            break
        print("Enter your date of birth MM-DD-YYYY")

    calculations = Numerology.Numerology(sNameTY, sDOBTY) #create
    print(calculations)#print results

main()