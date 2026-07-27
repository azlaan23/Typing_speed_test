import time
import json
import random
import os

class TypingTest:
    def __init__(self, samples_file='samples.json'):
        self.samples = self.load_samples(samples_file)
        self.history_file = 'history.json'

    def load_samples(self, file_path):
        try:
            with open(file_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return {"easy": ["The quick brown fox."]}

    def calculate_metrics(self, original, typed, elapsed_time):
        # WPM calculation: (total characters / 5) / time in minutes
        # Standard definition: 1 word = 5 characters
        words = len(typed) / 5
        minutes = elapsed_time / 60
        wpm = words / minutes if minutes > 0 else 0

        # Accuracy calculation
        correct_chars = 0
        min_len = min(len(original), len(typed))
        for i in range(min_len):
            if original[i] == typed[i]:
                correct_chars += 1
        
        accuracy = (correct_chars / len(original)) * 100 if len(original) > 0 else 0
        return round(wpm, 2), round(accuracy, 2)

    def save_result(self, wpm, accuracy, difficulty):
        history = []
        if os.path.exists(self.history_file):
            with open(self.history_file, 'r') as f:
                try:
                    history = json.load(f)
                except json.JSONDecodeError:
                    history = []
        
        history.append({
            "date": time.strftime("%Y-%m-%d %H:%M:%S"),
            "wpm": wpm,
            "accuracy": accuracy,
            "difficulty": difficulty
        })

        with open(self.history_file, 'w') as f:
            json.dump(history, f, indent=4)

    def show_stats(self):
        if not os.path.exists(self.history_file):
            print("\nNo history found yet!")
            return

        with open(self.history_file, 'r') as f:
            history = json.load(f)
        
        if not history:
            print("\nNo history found yet!")
            return

        # Calculate statistics
        wpms = [e['wpm'] for e in history]
        accuracies = [e['accuracy'] for e in history]
        avg_wpm = sum(wpms) / len(wpms)
        best_wpm = max(wpms)
        avg_acc = sum(accuracies) / len(accuracies)

        print("\n=== Statistics ===")
        print(f"Total Tests: {len(history)}")
        print(f"Average WPM: {avg_wpm:.2f}")
        print(f"Best WPM:    {best_wpm:.2f}")
        print(f"Average Acc: {avg_acc:.2f}%")

        # Leaderboard (Top 5 by WPM)
        print("\n--- Leaderboard (Top 5) ---")
        leaderboard = sorted(history, key=lambda x: x['wpm'], reverse=True)[:5]
        print(f"{'Rank':<5} | {'WPM':<8} | {'Accuracy':<10} | {'Difficulty'}")
        print("-" * 45)
        for i, entry in enumerate(leaderboard, 1):
            print(f"{i:<5} | {entry['wpm']:<8} | {entry['accuracy']:<10}% | {entry['difficulty']}")

        # Recent History
        print("\n--- Recent History ---")
        print(f"{'Date':<20} | {'WPM':<6} | {'Acc%':<6} | {'Diff'}")
        print("-" * 50)
        for entry in history[-5:]:
            print(f"{entry['date']:<20} | {entry['wpm']:<6} | {entry['accuracy']:<6} | {entry['difficulty']}")

    def run_test(self):
        print("\nChoose difficulty: 1. Easy  2. Medium  3. Hard")
        choice = input("Enter choice (1-3): ")
        diff_map = {"1": "easy", "2": "medium", "3": "hard"}
        difficulty = diff_map.get(choice, "easy")

        target_text = random.choice(self.samples[difficulty])
        
        print("\n--- Typing Test ---")
        print("Type the following text and press Enter:")
        print(f"\n\"{target_text}\"\n")
        
        input("Press Enter to START...")
        start_time = time.time()
        typed_text = input("> ")
        end_time = time.time()
        
        elapsed = end_time - start_time
        wpm, accuracy = self.calculate_metrics(target_text, typed_text, elapsed)
        
        print(f"\n--- Results ---")
        print(f"Time: {elapsed:.2f} seconds")
        print(f"WPM: {wpm}")
        print(f"Accuracy: {accuracy}%")
        
        self.save_result(wpm, accuracy, difficulty)

def main():
    test = TypingTest()
    while True:
        print("\n=== Python Typing Speed Test ===")
        print("1. Start Test")
        print("2. View History")
        print("3. Exit")
        
        choice = input("Select an option: ")
        if choice == '1':
            test.run_test()
        elif choice == '2':
            test.show_stats()
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
