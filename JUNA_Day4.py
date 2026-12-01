#დავალება1

import random
import string
answer1 = int(input("აკრიბე სასურველი პაროლის სიგრძე, მხოლოდ რიცხვი"))
answer2 = input("უნდა შეიცავდეს თუ არა პაროლი დიდ ასოებს: კი/არა")
answer3 = input("უნდა შეიცავდეს თუ არა პაროლი პატარა ასოებს: კი/არა")
answer4 = input("უნდა შეიცავდეს თუ არა პაროლი სიმბოლოებს: კი/არა")
answer5 = input("უნდა შეიცავდეს თუ არა პაროლი რიცხვებს: კი/არა")

password = []

if answer2 == "კი":
    password.extend(string.ascii_uppercase)
if answer3 == "კი":
    password.extend(string.ascii_lowercase)
if answer4 == "კი":
    password.extend(string.punctuation)
if answer5 == "კი":
    password.extend(string.digits)

generated_password = ""

for i in range(answer1):
    generated_password += random.choice(password)

print("შენი პაროლია:", generated_password)

#დავალება 2

password = input("მიუთითეთ სასურველი პაროლი")
georgian_letters = "აბგდევზთიკლმნოპჟრსტუფქღყშჩცძწჭხჯჰ"
while any(char in georgian_letters for char in password):
    password = input("პაროლი არ უნდა შეიცავდეს ქართულ ასოებს, შეიყვანეთ პაროლი თავიდან")
value = sum([len(password) >=8,
            any(char.islower() for char in password),
            any(char.isupper() for char in password),
            any(char.isdigit() for char in password),
            any(not char.isalnum() for char in password)])
if value ==5:
    print("strong")
elif value >=3:
    print("medium")
else:
    print("weak")

#დავალება 3

count = input("რამდენი სიმბოლოსგან უნდა შედგებოდეს თქვენი პაროლი?")
while not count.isdigit():
    count = input("პაროლი უნდა შედგებოდეს მხოლოდ ციფრებისგან, გთხოვთ აკრიბეთ მხოლოდ ციფრები")
    continue
count = int(count)
a, b = 1, 2
password = ""
while len(password) < count:
    password += str(a)
    a, b = b, a + b

print(password[:count])

#დავალება 4

answer = input("შეიყვანეთ სიტყვა პალინდრომი")

if answer == answer[::-1]:
    print("პალინდრომი")
else:
    print("არ არის პალინდრომი")



#დავალება 5
name = input("შეიყვანე ნებისმიერი სახელი ქართულად")
georgian_letters = "აბგდევზთიკლმნოპჟრსტუფქღყშჩცძწჭხჯჰ"
while not all(char in georgian_letters for char in name):
    name = input("შეიყვანე ნებისმიერი სახელი ქართულად")

nickname1 = name[:3]
nickname2 = name[:2] + "ი"
nickname3 = name + "კო"
nickname4 = name[:3] + "უნა"
nickname5 = name[:2] + "უშა"

print("შენი შესაძლო ზედმეტსახელებია:")
print(nickname1)
print(nickname2)
print(nickname3)
print(nickname4)
print(nickname5)

#დავალება 6
import random
answer = input("აკრიბე ნებისმიერი სასურველი და რაოდენობის რიცხვი გამოტოვებებით")
while any(not i.isdigit() for i in answer.split()):
    answer = input("აკრიბე ნებისმიერი სასურველი და რაოდენობის მხოლოდ რიცხვი")
answer = [int(i) for i in answer.split()]

print("აირჩიეთ სორტირების ტიპი:")
print("1 - ზრდადობით")
print("2 - კლებადობით")
print("3 - შემთხვევითი")
print("4 - მხოლოდ უნიკალური რიცხვები")

answer2 = input("სორტირების ტიპი ")
if answer2 == "1":
    answer.sort()
    print(answer)
elif answer2 == "2":
    answer.sort(reverse=True)
    print(answer)
elif answer2 == "3":
    random.shuffle(answer)
    print(answer)
elif answer2 == "4":
    answer = list(set(answer))
    print(answer)

#დავალება 7
text = input("აკრიფეთ სასურველი ტექსტი")

result = ""

for char in text:
    if char.isalpha() or char.isspace():
        result = result + char

print(result)

#დავალება 8

while True:
    numbers = input("აკრიბეთ სასურველი რიცხვები მძიმეებით")
    numbers = numbers.split(",")
    result = []

    for char in numbers:
        if char.isdigit():
            number = int(char)
            result.append(number)
        else:
            print("შეიყვანეთ მხოლოდ რიცხვები!")
            break
    else:
        break

while len(result) > 0:

    print(result)

    new_numbers = []

    for i in range(len(result) - 1):
        new_numbers.append(result[i] + result[i + 1])

    result = new_numbers

#დავალება 9
sentence = input("შეიყვანე წინადადება")
words = sentence.split()

word_count = {}

for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

print(word_count)

#დავალება 10

sentence = input("შეიყვანე წინადადება")
words = sentence.split()

word_length = {}

for word in words:
    word_length[word] = len(word)

print(word_length)

