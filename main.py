# Random Password Generator Project

import random

letters = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m",
           "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]

numbers = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]

symbols = ["!", "#", "$", "%", "&", "(", ")", "*", "+"]


print("Welcome to the PyPassword Generator!")
rand_letters = int(input("How many letters?"))
rand_numbers = int(input("How many numbers?"))
rand_symbols = int(input("How many symbols?"))

password_list = []
for i in range(rand_letters):
    password_list.append(random.choice(letters))

for i in range(rand_numbers):
    password_list.append(random.choice(numbers))

for i in range(rand_symbols):
    password_list.append(random.choice(symbols))

random.shuffle(password_list)
password = "".join(password_list)
print(f"Your password is: {password}")









   

