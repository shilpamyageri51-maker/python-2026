student = {
    "name": "shilpa",
    "age": 21,
    "course": "Python"
}
student["marks"] = 90
student["age"] = 22
del student["course"]
for key, value in student.items():
    print(key, ":", value)