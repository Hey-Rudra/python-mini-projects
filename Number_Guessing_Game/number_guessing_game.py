# 🎮 Number Guessing Game

# This project is slightly more challenging than the Student Marks Manager, but it's still beginner-friendly.

# You'll learn:

# ✅ random module
# ✅ while loops
# ✅ if-elif-else
# ✅ Functions
# ✅ Input validation
# ✅ Counting attempts
# ✅ Clean code structure


print("🎮 Welcome to the Number Guessing Game!I have chosen a number between 1 and 100.Can you guess it?")
import random
number = random.randint(1,100)
attampt = 0 
while True:
    guess = int(input("Enter ur guess :"))
    attampt += 1
    if number == guess:
        print(f"Congratulations!You guessed it in {attampt} attempts .")
        break
    elif guess > number:
        print("Too high!")
    elif guess < number:
        print("Too low!")
    