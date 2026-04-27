import datetime

from datetime import date

today = date.today()
print("Today's date:", today)
print('year:', today.year)
print('month:', today.month)
print('day:', today.day)

from datetime import time
t = time(7, 30, 45)
print("Time:", t)   
print('Hour:', t.hour)
print('Minute:', t.minute)
print('Second:', t.second)

from datetime import datetime

now = datetime.now()
print(now)

print(now.year)
print(now.month)
print(now.day)
print(now.hour)
print(now.minute)
print(now.second)

now = datetime.now()
print(now.strftime("%Y-%m-%d "))
print(now.strftime("%H:%M:%S"))
print(now.strftime("%d/%m/%Y"))
print(now.strftime("%A"))

date_str = "24-04-2026"
dt = datetime.strptime(date_str, "%d-%m-%Y")

print(dt)

from datetime import timedelta, datetime

now = datetime.now()

future = now + timedelta(days=5)
past = now - timedelta(days=3)

print(future)
print(past) 

day1 = datetime(2023, 1, 1)
day2 = datetime(2023, 1, 15)

delta = day2 - day1
print("Difference in days:", delta.days)

from datetime import datetime

dob = datetime(2003, 8, 15)
today = datetime.now()

age = today.year - dob.year
print("Age:", age)


