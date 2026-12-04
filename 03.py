students = {
    "Ali": {
        "Math": 18,
        "Physics": 16,
        "English": 20
    },

    "Sara": {
        "Math": 19,
        "Physics": 18,
        "English": 17
    },

    "Reza": {
        "Math": 15,
        "Physics": 14,
        "English": 16
    }
}

for name, courses in students.items():

    total = 0
    count = 0

    for subject, score in courses.items():
        total += score
        count += 1

    average = total / count

    print(name, "Average:", average)