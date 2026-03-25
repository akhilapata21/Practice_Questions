
students = {
    "Akhil": {"marks": [85, 90, 95]},
    "Amar": {"marks": [70, 80, 75]}
}

students["Chitta"] = {"marks": [88, 92]}
students["Akhil"]["marks"][0] = 100

for name, data in students.items():
    avg = sum(data["marks"]) / len(data["marks"])
    data["average"] = avg

topper = max(students.items(), key=lambda x: x[1]["average"])
print("Topper:", topper[0], "with average", topper[1]["average"])