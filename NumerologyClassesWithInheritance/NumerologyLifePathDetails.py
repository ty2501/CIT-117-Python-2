#Name: Tim Y
#Assignment: Numerology Classes with Inheritance
#1. I liked working with the @property decorator
#2. I struggled with __str__ in the parent class, I had a TypeError because I had called the property methods with ()
#Decoration allows a coder to wrap a function inside another function to add new abilities without changing the original code.
#It is helpful because it reduces redundancy and keeps the code clean and readable.
#Share 2 things you learned:
#1. How to use decorators
#2. How to add onto a pre-existing class

class Numerology:
    def __init__(self, sNameTY, sDOBTY):
        self.__sNameTY = sNameTY
        self.__sDOBTY = sDOBTY
        self.__sVowelsTY = "AEIOU"

        self.__iPersonality = 0 #initialize attributes
        self.__iSoul = 0
        self.__iLifePath = 0
        self.__iAttitude = 0
        self.__iBirthday = 0
        self.__iPower = 0

        dobDigits = [int(char) for char in sDOBTY if char.isdigit()] #check if digit and create list
        if len(dobDigits) >= 4:
            self.__iAttitude = self.__getReducedValue(sum(dobDigits[:4])) #reduces after calculating
            self.__iBirthday = self.__getReducedValue(sum(dobDigits[2:4]))
        if dobDigits:
            self.__iLifePath = self.__getReducedValue(sum(dobDigits))
        # separate letter values into vowels for soul, all others for personality
        soulTotal = 0
        personalityTotal = 0
        for char in self.__sNameTY.upper():
            val = self.__convertCharToInt(char)
            if val > 0:
                if char in self.__sVowelsTY:
                    soulTotal += val
                else:
                    personalityTotal += val
        #reduce to single digits and compute
        self.__iSoul = self.__getReducedValue(soulTotal)
        self.__iPersonality = self.__getReducedValue(personalityTotal)
        self.__iPower = self.__getReducedValue(self.__iSoul + self.__iPersonality)

    def __convertCharToInt(self,sCharacter):  # big ups to this function which replaces the dictionary that was used initially
        iCharacterToNumberValue = 0
        if sCharacter.isalpha():
            iCharacterToNumberValue = ((ord(sCharacter.upper()) - 65) % 9 + 1)  # convert letter to 1-9 numerology number using its ordinal value
        return iCharacterToNumberValue
    def __getReducedValue(self, num): #sum digits until 1 digit left
        while len(str(num)) > 1:
            num = (num % 10) + (num // 10)
        return num
    #property getters
    @property
    def Name(self):
        return self.__sNameTY
    @property
    def Birthdate(self):
        return self.__sDOBTY
    @property
    def Attitude(self):
        return self.__iAttitude
    @property
    def BirthDay(self):
        return self.__iBirthday
    @property
    def LifePath(self):
        return self.__iLifePath
    @property
    def Personality(self):
        return self.__iPersonality
    @property
    def Soul(self):
        return self.__iSoul
    @property
    def PowerName(self):
        return self.__iPower

    def __str__(self) -> str: #builds formatted string from property getters
        return (f"Name: {self.Name}\n"
                f"Birthdate: {self.Birthdate}\n"
                f"Attitude: {self.Attitude}\n"
                f"BirthdayNumber: {self.BirthDay}\n"
                f"LifePath: {self.LifePath}\n"
                f"Personality: {self.Personality}\n"
                f"Power: {self.PowerName}\n"
                f"Soul: {self.Soul}")
class NumerologyExtra(Numerology): #subclass
    def __init__(self, sNameTY, sDOBTY):
        super().__init__(sNameTY, sDOBTY) #initialize parent class attributes
        self.__LifePathDescription = {
            1: "The Independent: Wants to work/think for themselves.",
            2: "The Mediator: Avoids conflict and wants love and harmony.",
            3: "The Performer: Likes music, art, and to perform or get attention.",
            4: "The Teacher/Truth Seeker: Is meant to be a teacher or mentor and is truthful.",
            5: "The Adventurer: Likes to travel and meet others, often an extrovert",
            6: "The Inner Child: Is meant to be a parent and/or one that is young at heart.",
            7: "The Naturalist: Enjoy nature and water and alternative life paths, open to spirituality.",
            8: "The Executive: Gravitates to money and power.",
            9: "The Humanitarian: Helps others and/or experiences pain and learns the hard way.",
        }
    @property
    def LifePathDescription(self):
        return self.__LifePathDescription.get(self.LifePath) #looks up description using the LifePath number
    def __str__(self) -> str: return \
        (f"{super().__str__()}\n" #Access parent class __str__
         f"Life Path Description: {self.LifePathDescription}") #append Life Path description line
