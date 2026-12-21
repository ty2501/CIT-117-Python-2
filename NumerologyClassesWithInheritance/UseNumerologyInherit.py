#Name: Tim Y
#Assignment: Numerology Classes with Inheritance
#1. I liked working with the @property decorator
#2. I struggled with NumerologyExtra, I had a TypeError because I had called the property methods with ()
#Decoration allows a coder to wrap a function inside another function to add new abilities without changing the original code.
#It is helpful because it reduces redundancy and keeps the code clean and readable.
#Share 2 things you learned:
#1. How to use decorators
#2. How to add onto a pre-existing class
from NumerologyLifePathDetails import NumerologyExtra
#test: john smith 03-15-1962 numbers: 9,6,9,2,8,6
def main():
    def PromptForInput(prompt, error): #handles user input
        while True:
            value = input(prompt).strip()
            if value:
                return value
            print(error)
    print("Numerology")
    sNameTY = PromptForInput("Enter your name: ", "Enter a valid name")
    while True:
        sRawDOBTY = PromptForInput("Enter your date of birth: ", "Enter your date of birth\nMM-DD-YYYY | MM/DD/YYYY")
        sDOBTY = sRawDOBTY.replace("-", "").replace("/", "") #cleans up user input
        if len(sDOBTY) == 8 and sDOBTY.isdigit():
            break
        print("Enter your date of birth\nMM-DD-YYYY | MM/DD/YYYY")
    calculations = NumerologyExtra(sNameTY, sDOBTY) #create
    print(calculations)#print results from __str__

main()