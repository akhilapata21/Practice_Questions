
class Book:
    def __init__(self, title):
        self.title = title
        print(f"Book '{title}' added")
    def __del__(self):
        print(f"Book '{self.title}' removed")

class Member:
    def __init__(self, name):
        self.name = name
        print(f"Member '{name}' registered")