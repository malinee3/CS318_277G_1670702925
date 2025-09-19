class Item:
    def __init__(self):
        self.__price = 0.0

    def getPrice(self):
        return self.__price

    def setPrice(self, p: float):
        self.__price = p

