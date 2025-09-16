import random
import json
import os

# ------------------ NUMBER GUESSING GAME ------------------ #
class NumberGuessingGame:
    def __init__(self, score_file="scores.json"):
        self.score_file = score_file
        self.scores = self.load_scores()

    def load_scores(self):
        if os.path.exists(self.score_file):
            with open(self.score_file, "r") as f:
                try:
                    return json.load(f)
                except json.JSONDecodeError:
                    return {}
        return {}

    def save_scores(self):
        with open(self.score_file, "w") as f:
            json.dump(self.scores, f, indent=4)

    def choose_level(self):
        print("\n--- Choose Difficulty ---")
        print("1. Easy (1-10)")
        print("2. Medium (1-50)")
        print("3. Hard (1-100)")
        
        while True:
            choice = input("Enter choice: ").strip()
            if choice == "1":
                return 1, 10, 5
            elif choice == "2":
                return 1, 50, 7
            elif choice == "3":
                return 1, 100, 10
            else:
                print("Invalid choice, try again!")

    def play(self, player):
        low, high, attempts = self.choose_level()
        number = random.randint(low, high)
        print(f"\nI picked a number between {low} and {high}. You have {attempts} attempts!")

        for attempt in range(1, attempts + 1):
            try:
                guess = int(input(f"Attempt {attempt}/{attempts} - Your guess: "))
            except ValueError:
                print("Enter a valid number!")
                continue

            if guess == number:
                print(f"🎉 Correct! You guessed the number in {attempt} attempts!")
                score = (high - low + 1) - attempt * 2
                self.update_score(player, score)
                break
            elif guess < number:
                print("Too low!")
            else:
                print("Too high!")
        else:
            print(f"❌ Out of attempts! The number was {number}.")

    def update_score(self, player, score):
        if player not in self.scores or score > self.scores[player]:
            self.scores[player] = score
            print(f"💾 New High Score for {player}: {score}")
            self.save_scores()

    def show_scores(self):
        if not self.scores:
            print("No scores yet.")
            return
        print("\n--- High Scores ---")
        for player, score in sorted(self.scores.items(), key=lambda x: x[1], reverse=True):
            print(f"{player}: {score}")


# ------------------ MAIN PROGRAM ------------------ #
def main():
    game = NumberGuessingGame()
    print("Welcome to the Number Guessing Game!")
    player = input("Enter your name: ").strip()

    while True:
        print("\n--- MENU ---")
        print("1. Play Game")
        print("2. Show Scores")
        print("3. Exit")

        choice = input("Enter choice: ").strip()
        if choice == "1":
            game.play(player)
        elif choice == "2":
            game.show_scores()
        elif choice == "3":
            print("Thanks for playing! Bye!")
            break
        else:
            print("Invalid choice, try again!")


if __name__ == "__main__":
    main()
