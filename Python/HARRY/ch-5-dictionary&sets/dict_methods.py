marks = {
    "A": 4.0,
    "B": 3.7,
    "C": 3.3,
    4.5: "A+",
}
print(marks, type(marks))
print(marks.keys())
print(marks.values())
print(marks["A"])
print(marks["B"])
print(marks["C"])
print(marks[4.5])

marks.update( {"D": 2.7, "C": 2.0})
print(marks)
