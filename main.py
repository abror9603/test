class Animals:
    
    def sound(self, item):
        return f"{item} ovozi"
    
    def move(self, item):
        return f"{item} harakati"
    
    def eat(self, item):
        return f"{item} ovqatlanishi"
    
    # method - metodlar - class ichidagi funksiyalar
    
    
dog = Animals()
print(dog.sound("Reks"))


cat = Animals()
print(cat.sound("Baroq"))

chicken = Animals()
print(chicken.move("Qush"))