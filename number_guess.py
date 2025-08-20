"""
import random

def number_guess_game():
    print("Welcome to the Number Guessing Game!")
    
    while True:
       
        number_to_guess = random.randint(1, 100)
        attempts = 0
        
        print("\nI have chosen a number between 1 and 100. Can you guess it?")
        
        while True:
            try:
                guess = int(input("Enter your guess: "))
                attempts += 1

                if guess < number_to_guess:
                    print("Too Low! Try again.")
                elif guess > number_to_guess:
                    print("Too High! Try again.")
                else:
                    print(f"Congratulations! You guessed it in {attempts} attempts.")
                    break
            except ValueError:
                print("Please enter a valid number!")
        
    
        play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()
        if play_again not in ("yes", "y"):
            print("Thanks for playing! Goodbye!")
            break


if __name__ == "__main__":
    number_guess_game()
    """



import time
import os

def digital_clock():
    try:
        while True:
            
            current_time = time.strftime("%H:%M:%S")

            
            os.system('cls' if os.name == 'nt' else 'clear')

           
            print("⏰ Digital Clock")
            print("-----------------")
            print(f"   {current_time}")
            print("-----------------")
            print("Press Ctrl+C to stop the clock.")

           
            time.sleep(1)

    except KeyboardInterrupt:
        print("\n🛑 Clock stopped by user.")


if __name__ == "__main__":
    digital_clock()
 