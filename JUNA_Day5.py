#დავალება1
from itertools import permutations

word = "ABCD"

print(list(permutations(word)))
print(len(list(permutations(word))))

#დავალება2

from datetime import date, timedelta

today = date.today()

future = today + timedelta(days=7)

print(today)
print(future)

#დავალება3

year = int(input("შეიყვანეთ წელი"))

if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
    print("ნაკიანი წელია")
else:
    print("არ არის ნაკიანი წელი")

#დავალება4

from itertools import combinations

number_list = [1,2,3,4,5]

print(list(combinations(number_list,3)))

#დავალება5

from itertools import combinations

word = "XYZ"

for i in range(1, 4):
    print(list(combinations(word,i)))

#დავალება6

from datetime import date, timedelta

birthday_year = int(input("შეიყვანეთ დაბადების წელი"))
birthday_month = int(input("შეიყვანეთ დაბადების თვე"))
birthday_day = int(input("შეიყვანეთ დაბადების რიცხვი"))

birthday = date(birthday_year, birthday_month, birthday_day)
today = date.today()
next_birthday = date(today.year, birthday_month, birthday_day)
congrats = next_birthday - today
print(f"შენს დაბადების დღემდე დარჩენილია {congrats} დღე")

if next_birthday < today:
    next_birthday = date(today.year + 1, birthday_month, birthday_day)

#დავალება7
from itertools import combinations, permutations
import random

number_list = (1,2,3,4,5,6)
password_by_system = tuple(random.sample(number_list,4))


password_by_me = list(permutations(number_list,4))
for i in password_by_me:
    print(i)
    if i == password_by_system:
        print("პაროლი სწორია, საცავი გახსნილია")
        break
    else:
        print("შემდეგი მცდელობა")