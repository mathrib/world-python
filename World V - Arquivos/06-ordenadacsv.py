courses = []

with open("courses.csv", "r", encoding="utf-8") as file:
    for line in file:
        row = line.rstrip().split(",")
        courses.append(f"{row[0]}-{row[1]}")

for course in sorted(courses):
    print(course)