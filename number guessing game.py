import random

secret = random.randint(1, 50)
lives = 5
while lives > 0:
    guess = int(input("Guess a number (1 to 50): "))

    # Part 2: Say if the guess is right
    if guess == secret:
        print("You got it! You win!")
        break
    else:
        lives -= 1
        diff = abs(secret - guess)
        if diff <= 5:
            print("Hint: Hot")
        elif diff <= 10:
            print("Hint: Warm")
        elif diff <= 20:
            print("Hint: Cold")
        else:
            print("Hint: Ice cold")
            hearts = ""
        for i in range(lives):
            hearts += "<3 "
        print("Lives left:", hearts)

if lives == 0:
    print("Game over! The secret number was", secret)
