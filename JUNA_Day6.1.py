#დავალება1

#word = "CODE"
#for i in word:
 #   print(i)

def letters():
    word = "CODE"
    for letter in word:
        yield letter
for j in letters():
    print(j)

#დავალება2

arr = [1, 2, 3,4,5,6,7,8,9]
length = len(arr)
number = int(input(f"დაწერე კონკრეტული რიცხვი 0-დან {length - 1}-მდე"))
if length -1 >= number:
    print(arr[number])
else:
    print(f"დაწერე {length}-ზე ნაკლები რიცხვი")

#დავალება4

import random
words = ("ქვა", "ბადე", "მაკრატელი")
system_point = 0
juna_point = 0
while system_point < 3 and juna_point < 3:
    juna_choice = input("რომელს ირჩევ: ქვა, ბადე, მაკრატელი: ")
    system_choice = random.choice(words)

    if juna_choice == system_choice:
        print("ფრეა")
    elif juna_choice == "ქვა" and system_choice == "მაკრატელი":
        print("1 ქულა ჯუნას სასარგებლოდ")
        juna_point += 1
    elif juna_choice == "მაკრატელი" and system_choice == "ქვა":
         print("1 ქულა ჯუნას საწინააღმდეგოდ")
         system_point += 1
    elif juna_choice == "ბადე" and system_choice == "მაკრატელი":
         print("1 ქულა ჯუნას საწინააღმდეგოდ")
         system_point += 1
    elif juna_choice == "მაკრატელი" and system_choice == "ბადე":
         print("1 ქულა ჯუნას სასარგებლოდ")
         juna_point += 1
    elif juna_choice == "ბადე" and system_choice == "ქვა":
         print("1 ქულა ჯუნას სასარგებლოდ")
         juna_point += 1
    elif juna_choice == "ქვა" and system_choice == "ბადე":
         print("1 ქულა ჯუნას საწინააღმდეგოდ")
         system_point += 1

if juna_point == 3:
        print("ჯუნამ გაიმარჯვა!")

elif system_point == 3:
        print("ჯუნამ წააგო!")

#დავალება 5

import random
numbers = [1, 2, 3, 4, 5, 6]

while True:
    gamer1 = random.choice(numbers)
    gamer2 = random.choice(numbers)
    print(f"Gamer 1: {gamer1}")
    print(f"Gamer 2: {gamer2}")
    if gamer1 == gamer2:
        print("ფრეა, ვაგრძელებთ თამაშს")
        continue
    elif gamer1 > gamer2:
        print("1 ქულა Gamer1-ის სასარგებლოდ")
        answer = input("ვაგრძელებთ თამაშს? კი/არა")
        if answer == "არა":
            print("თამაში დასრულდა!")
            break

    else:
        print("Gamer 2-მა მოიგო!")
        answer = input("მისცეს Gamer 1-ს კიდევ ერთი შანსი? კი/არა: ")
        if answer == "არა":
            print("თამაში დასრულდა!")
            break
