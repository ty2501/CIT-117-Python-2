#Name: Tim Y
#Assignment: Numerology Classes
#There is a lot of repetitive code in here.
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
