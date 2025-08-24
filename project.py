import random
import json
import os

HIGHSCORE_FILE = "highscore.json"

def generate_number():
    return random.randint(1, 100)

def get_player_guess():
    while True:
        try:
            guess = int(input("Guess a number between 1 and 100: "))
            if 1 <= guess <= 100:
                return guess
        except ValueError:
            pass

def check_guess(guess, target):
    if guess < target:
        return "Too low"
    elif guess > target:
        return "Too high"
    else:
        return "Correct"

def save_highscore(attempts):
    current = load_highscore()
    if current is None or attempts < current:
        with open(HIGHSCORE_FILE, "w") as f:
            json.dump({"best": attempts}, f)

def load_highscore():
    if os.path.exists(HIGHSCORE_FILE):
        with open(HIGHSCORE_FILE, "r") as f:
            data = json.load(f)
            return data.get("best")
    return None

def main():
    number = generate_number()
    attempts = 0

    while True:
        guess = get_player_guess()
        attempts += 1
        result = check_guess(guess, number)
        print(result)
        if result == "Correct":
            print(f"You got it in {attempts} attempts.")
            save_highscore(attempts)
            break

if __name__ == "__main__":
    main()
