
                                # Nested Dictionary

students = {
    "Ravi": {"Math": 90, "Science": 85},
    "Priya": {"Math": 95, "Science": 92}
}

print(students["Ravi"])
print(students["Ravi"]["Math"])
print(students["Ravi"]["Science"])

for name, submarks in students.items():
   # print("name  ", name , "  submarks ",submarks)
    for sub , marks in submarks.items():
        print(f"student name is {name} , subject is {sub} & marks : {marks}")

    

