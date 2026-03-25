
menu = {"Pizza": 200, "Burger": 100, "Pasta": 150}
order = []
tax_rate = 0.05

while True:
    item = input("Enter item (or 'done'): ")
    if item == "done":
        break
    if item in menu:
        order.append(menu[item])

total = sum(order)
bill = total + total * tax_rate
print("Total Bill:", bill)