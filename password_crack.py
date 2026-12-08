from random import randint

password = input("Enter your password: ")

Al = [
    'A', 'B', 'C', 'D', 'E', 'F', 'G',
    'H', 'I', 'J', 'K', 'L', 'M', 'N',
    'O', 'P', 'Q', 'R', 'S', 'T', 'U',
    'V', 'W', 'X', 'Y', 'Z'
]

guess = ""

while guess != password:
    guess = ""

    for i in range(len(password)):
        guessed_password = Al[randint(0, 25)]
        guess = str(guessed_password) + str(guess)

    print(guess)

print("Password matched!")