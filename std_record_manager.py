
records = []

while True:
    name = input("Enter name (or 'stop'): ")
    if name == "stop":
        break
    roll = input("Enter roll number: ")
    marks = int(input("Enter marks: "))
    records.append({"name": name, "roll": roll, "marks": marks})

for r in records:
    status = "Pass" if r["marks"] >= 40 else "Fail"
    print(r["name"], "-", status)
