import random

digits = list("0123456789")
random.shuffle(digits)
secret = "".join(digits[:3])

print("Welcome to Fermi, Pico, Bagels!")
print("Guess the 3-digit number.")
print("Fermi = Right digit, right place")
print("Pico = Right digit, wrong place")
print("Bagels = No correct digits")

for chance in range(1, 11):
    guess = input(f"\nGuess {chance}: ")

    if len(guess) != 3 or not guess.isdigit() or len(set(guess)) != 3:
        print("Enter a valid 3-digit number with no repeated digits.")
        continue

    if guess == secret:
        print("You guessed the number!")
        break

    clues = []

    for i in range(3):
        if guess[i] == secret[i]:
            clues.append("Fermi")
        elif guess[i] in secret:
            clues.append("Pico")

    if len(clues) == 0:
        print("Bagels")
    else:
        clues.sort()
        print(" ".join(clues))

else:
    print("You lost!")
    print("The number was", secret)