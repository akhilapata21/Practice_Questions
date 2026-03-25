
class Student:
    def __init__(self, name):
        self.name = name
    def study(self):
        print(self.name, "is studying")

class Teacher:
    def __init__(self, name):
        self.name = name
    def teach(self):
        print(self.name, "is teaching")

class Admin:
    def __init__(self, name):
        self.name = name
    def manage(self):
        print(self.name, "is managing school")