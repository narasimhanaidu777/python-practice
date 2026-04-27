# import csv

# with open('examples.csv', 'r') as file:
#     reader = csv.reader(file)
#     for row in reader:
#         print(row)

# import csv

# with open("data.csv", "w", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow(["Name", "Age", "City"])
#     writer.writerow(["Rahul", 23, "Mumbai"])

#     import csv

# with open("data.csv", "r") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         print(row["Name"], row["Age"])

# import csv

# data = [
#     {"Name": "Amit", "Age": 24, "City": "Pune"},
#     {"Name": "Sara", "Age": 22, "City": "Hyderabad"}
# ]

# with open("data.csv", "w", newline="") as file:
#     fieldnames = ["Name", "Age", "City"]
#     writer = csv.DictWriter(file, fieldnames=fieldnames)

#     writer.writeheader()
#     writer.writerows(data)        

import csv
with open('examples.csv', 'r') as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)