
class Students:
    def __init__(self,name,age,city):
        self.name = name
        self.age = age
        self.city = city

    def __str__(self):
        return f"Student {self.name} age :{self.age} from {self.city}"
    
    