import random

import random

def guessing_game():
    print("Welcome to the Random Number Guessing Game.")
    print("=" * 50)
    
    user_name = input("📝 What is your name? ")
    print(f"👋 Nice to meet you, {user_name}!\n")
    
    random_number = random.randint(1, 100)
    guess = 0
    tries = 0
    
    print("🤔 I'm thinking of a number between 1-100...")
    
    while guess != random_number:
        guess = int(input("💭 Guess a number between 1-100: "))
        tries += 1
        
        if guess == random_number:
            print(f"\n🎉 Correct answer, {user_name}!")
            print(f"⭐ It took you {tries} tries!")
            print("=" * 50)
        elif guess < random_number:
            print(f"📈 Too low. Tries: {tries}\n")
        else:
            print(f"📉 Too high. Tries: {tries}\n")

if __name__ == "__main__":
    guessing_game()