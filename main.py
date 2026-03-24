import csv

# with open("student_Data.csv") as data_file:
#     data = data_file.readlines()
#     print(data)

# with open("student_Data.csv") as data_file:
#     data = csv.reader(data_file)
#     for row in data:
#         print(row)

# with open("student_Data.csv") as data_file:
#     data = csv.reader(data_file)
#     mean_age = []
#     for row in data:
#         mean_age.append(row[1])
#     print(mean_age)

# mean_age = []
# with open("student_Data.csv") as data_file:
#     data = csv.reader(data_file)
#     for row in data:
#         if row[1] != "Age":
#             mean_age.append(int(row[1]))
#     # print(mean_age)
# print(sum(mean_age))

# age = []
# with open("student_Data.csv") as data_file:
#     data = csv.reader(data_file)
#     for row in data:
#         if row[1] != "Age":
#            age.append(int(row[1]))
    
# average_age = sum(age) / len(age)
# print(average_age)
  
# if we want our data to appear in CSV format not list format

# student_dict = {
#     "name": "Maryam", "Score": 85
# }

# with open("student_Data.csv") as file_data:
#     reader = csv.DictReader(file_data)
#     for row in reader:
#         # print(row)
#         print(f"Student Name: {row["Name"]}, Student Scores: {row["Scores"]}")

data = [["name", "scores"],
       ["Emma", 25],
       ["Liam", 45],

]

with open("new_studentData.csv", "w", newline = '' ) as file:
    writer = csv.writer(file)
    writer.writerows(data)

new_studentEntry = [["Blessing", 89],
                   ["Isah", 45],
                   ["Aisha", 78]
                   ]
with open("new_studentData.csv", "a", newline= "" ) as file:
    writer = csv.writer(file)
    writer.writerows(new_studentEntry)