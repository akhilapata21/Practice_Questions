

x = [1,2,3]    
print(x * 2) 
#1. [1,2,3,1,2,3]

print(bool("")) 
 # 2.False

#3.List is mutable.

print(10 == 10.0) 
 # 4.True

a = [1,2,3]    
b = a 
b.append(4)    
print(a) 
#5. [1,2,3,4]

def func(x=[]): 
    x.append(1)       
    return x 
print(func())    
print(func()) 
#6. [1] 
#   [1,1]

for i in range(5): 
    if i == 3:            
        break        
print(i) 
#7. 3

try:        
    print(10/0)    
except: 
    print("Error")   
finally: 
    print("Done") 
#8. Error
#   Done



#9.	Write a program to: 
	#Take input string 
	#Count vowels and consonants 

string = input("Enter a string: ")
vowels = "aeiouAEIOU"
vowel_count = 0
consonant_count = 0
for char in string:
    if char in vowels:
        vowel_count += 1
    elif char.isalpha():
        consonant_count += 1
print("Vowels:", vowel_count)
print("Consonants:", consonant_count)



#10.Write a program to: 
#	Read a file 
#	Count number of lines, words and characters

filename = input("Enter filename: ")
with open(filename, 'r') as file:
    lines = file.readlines()
    line_count = len(lines)
    word_count = sum(len(line.split()) for line in lines)
    char_count = sum(len(line) for line in lines)
print("Lines:", line_count)
print("Words:", word_count)
print("Characters:", char_count)


#11.Write a program: 
#	Create a class BankAccount 
#	Methods: deposit, withdraw, check balance 


class BankAccount:
    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
        else:
            print("Insufficient funds")

    def check_balance(self):
        return self.balance
account = BankAccount()
account.deposit(100)
account.withdraw(30)
print("Balance:", account.check_balance())


#12. Write a program: 
#	Accept list of numbers 
#	Remove duplicates 
#	Sort it without using sort() 

numbers = input("Enter numbers separated by space: ").split()
unique_numbers = list(set(numbers))
sorted_numbers = []
while unique_numbers:
    min_num = min(unique_numbers)
    sorted_numbers.append(min_num)
    unique_numbers.remove(min_num)
print("Sorted unique numbers:", sorted_numbers)


#13. Write a program using lambda + map + filter: 
#    Square only even numbers from list 

numbers = [1, 2, 3, 4, 5, 6]
squared_evens = list(map(lambda x: x**2, filter(lambda x: x % 2 == 0, numbers)))
print("Squared even numbers:", squared_evens)



#16. Write a program: 
#	Simulate login system 
#	Use file to store username/password

def register():
    username = input("Enter username: ")
    password = input("Enter password: ")
    with open("users.txt", "a") as file:
        file.write(f"{username}:{password}\n")
    print("Registration successful") 

def login():
    username = input("Enter username: ")
    password = input("Enter password: ")
    with open("users.txt", "r") as file:
        users = file.readlines()
        for user in users:
            stored_username, stored_password = user.strip().split(":")
            if username == stored_username and password == stored_password:
                print("Login successful")
                return
    print("Invalid username or password")

while True:
    print("\n1. Register\n2. Login\n3. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        register()
    elif choice == "2":
        login()
    elif choice == "3":
        break




#17. Exception Handling: 
#	Create custom exception "InvalidAgeError" 
#	Raise error if age < 18 

class InvalidAgeError(Exception):
    pass

age = int(input("Enter age: "))
if age < 18:
    raise InvalidAgeError("Age must be at least 18")




#18. Create a Tkinter form: 
#	Name input 
#	Submit button 
#	Show entered name 

import tkinter as tk
def submit():
    name = entry.get()
    label.config(text=f"Hello, {name}!")
root = tk.Tk()
root.title("Name Form")
entry = tk.Entry(root)
entry.pack()
button = tk.Button(root, text="Submit", command=submit)
button.pack()
label = tk.Label(root, text="")
label.pack()
root.mainloop()


#19. Python + SQL: 
#	Connect database 
#	Create table Student 
#	Insert 3 records 
#	Fetch and display all 

import mysql.connector
conn = mysql.connector.connect(
    user="root",
    password="Akhil@176",
    host="localhost",
    port=3306   
)
if conn.is_connected():
    print("connected")

# Create cursor
cursor = conn.cursor()
cursor.execute("USE gietu")
# Create table
cursor.execute("CREATE TABLE IF NOT EXISTS Student (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255), age INT)")
# Insert records   
cursor.execute("INSERT INTO Student (name, age) VALUES ('Akhil', 19)")
cursor.execute("INSERT INTO Student (name, age) VALUES ('Binu', 20)")
cursor.execute("INSERT INTO Student (name, age) VALUES ('Rudra', 21)")
conn.commit()
# Fetch and display records
cursor.execute("SELECT * FROM Student")
rows = cursor.fetchall()
for row in rows:
    print(row)
conn.close()







 






 


    






