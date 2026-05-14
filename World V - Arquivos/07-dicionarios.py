courses = []

with open("courses.csv", "r", encoding="utf-8") as file:
    for line in file:
        row = line.rstrip().split(",")
        course = {}
        course["language"] = row[0]
        course["category"] = row[1]
        courses.append(course)
print(courses)

