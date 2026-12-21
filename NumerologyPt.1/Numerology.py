#Name: Tim Y
#Assignment: Numerology Classes
#There is a lot of repetitive code in here.
''' Prof. C's recommendations:
To put it bluntly you had a LOT of REDUNDANT code that was repeated in multiple places/functions :(
- I strongly recommend you declare six private variables to store the computed results. This is encapsulation separating the data and the methods that operate on the data.
- You can then put ALL your computing logic in the __init__ of the class. That way all the logic is done once when the class is loaded and you can take the performance hit to calculate the numbers while the class is being loaded in the Constructor.
- The way you coded it you process the name more than once to get the vowels and the consonants. You also processed the date multiple times in different methods.  If you did all the numerology code in the constructor you could save execution.
- Your "getter" methods would only need to return the pre-computed values instead of processing the name and/or dates. Making your get functions accessors only. '''
class Numerology:
    def __init__(self, sNameTY, sDOBTY): #initialization
        self.__sNameTY = sNameTY
        self.__sDOBTY = sDOBTY
        self.__dobDigits = [int(char) for char in sDOBTY if char.isdigit()] #check if digit and create list
        self.__sVowelsTY = "AEIOU"
        self.__charDict = {
            "A": "1", "J": "1", "S": "1",
            "B": "2", "K": "2", "T": "2",
            "C": "3", "L": "3", "U": "3",
            "D": "4", "M": "4", "V": "4",
            "E": "5", "N": "5", "W": "5",
            "F": "6", "O": "6", "X": "6",
            "G": "7", "P": "7", "Y": "7",
            "H": "8", "Q": "8", "Z": "8",
            "I": "9", "R": "9"
        }
    def _getReducedValue(self, num): #private function that reduces to a single number
        while num > 9:
            num = sum(int(digit) for digit in str(num))
        return num
    def getName(self):
        return self.__sNameTY
    def getBirthdate(self):
        return self.__sDOBTY

    def getAttitude(self):
        total = sum(self.__dobDigits[:4]) #slicing and addition
        return self._getReducedValue(total)
    def getBirthDay(self):
        birthday = sum(self.__dobDigits[2:4])
        return self._getReducedValue(birthday)
    def getLifePath(self):
        total = sum(self.__dobDigits)
        return self._getReducedValue(total)
    def getPersonality(self):
        total = 0
        for char in self.__sNameTY.upper():
            if char.isalpha() and char not in self.__sVowelsTY: #non vowel number
                total += int(self.__charDict.get(char, '0'))
        return self._getReducedValue(total)
    def getSoul(self):
        iTotalTY = 0
        for char in self.getName().upper():
            if char in self.__sVowelsTY:
                iTotalTY += int(self.__charDict.get(char, '0')) #calculates the reduced sum of vowel letters in the name
        return self._getReducedValue(iTotalTY)
    def getPowerName(self):
        total = self.getSoul() + self.getPersonality() #calculates the power
        return self._getReducedValue(total)
    def __str__(self) -> str: #returns all values
        return (f"Name: {self.getName()}\nBirthdate: {self.getBirthdate()}\nAttitude: {self.getAttitude()}"
                f"\nBirthdayNumber: {self.getBirthDay()}\nLifePath: {self.getLifePath()}\nPersonality: {self.getPersonality()}"
                f"\nPower: {self.getPowerName()}\nSoul: {self.getSoul()}")
