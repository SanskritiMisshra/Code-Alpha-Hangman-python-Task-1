import random
import os
import sys

# Enable ANSI escape sequences on Windows
os.system('')

# ANSI Color Codes for terminal UI
class Colors:
    HEADER = '\033[95m'  # Magenta
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    RESET = '\033[0m'
    BOLD = '\033[1m'

# Define exactly 5 words for the game
WORDS = ["PYTHON", "TERMINAL", "DEVELOPER", "SOFTWARE", "ENGINEER"]

# ASCII art for the hangman progression
HANGMAN_PICS = [
    """
       +---+
       |   |
           |
           |
           |
           |
    =========""",
    """
       +---+
       |   |
       O   |
           |
           |
           |
    =========""",
    """
       +---+
       |   |
       O   |
       |   |
           |
           |
    =========""",
    """
       +---+
       |   |
       O   |
      /|   |
           |
           |
    =========""",
    """
       +---+
       |   |
       O   |
      /|\\  |
           |
           |
    =========""",
    """
       +---+
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========""",
    """
       +---+
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    ========="""
]

def clear_terminal():
    """Clears the terminal screen for a cleaner UI."""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_welcome_screen():
    """Displays the game title and basic instructions."""
    clear_terminal()
    print(f"{Colors.CYAN}" + "=" * 50)
    print(" " * 15 + f"{Colors.BOLD}{Colors.HEADER}H A N G M A N{Colors.CYAN}" + " " * 15)
    print("=" * 50 + f"{Colors.RESET}")
    print(f"\n{Colors.BOLD}Welcome to the Hangman Terminal Game!{Colors.RESET}")
    print(f"{Colors.YELLOW}Instructions:{Colors.RESET}")
    print("- I will choose a secret word.")
    print("- You must guess it one letter at a time.")
    print(f"- You have {Colors.RED}6 incorrect guesses{Colors.RESET} before you lose.")
    print("- Letters only. No numbers or special characters.")
    print(f"\n{Colors.GREEN}Good luck!{Colors.RESET}\n")
    print(f"{Colors.CYAN}" + "=" * 50 + f"{Colors.RESET}")
    input(f"\n{Colors.BOLD}Press Enter to start playing...{Colors.RESET}")

def display_game_state(word, guessed_letters, wrong_guesses):
    """Prints the current state of the game (ASCII art, word, guessed letters)."""
    clear_terminal()
    
    # Display the appropriate hangman ASCII art in Yellow
    print(f"{Colors.YELLOW}{HANGMAN_PICS[wrong_guesses]}{Colors.RESET}")
    print(f"\n{Colors.CYAN}" + "=" * 50 + f"{Colors.RESET}")
    
    # Display the word with underscores for hidden letters
    display_word = " ".join([letter if letter in guessed_letters else "_" for letter in word])
    print(f"\n{Colors.BOLD}Word: {Colors.GREEN}{display_word}{Colors.RESET}")
    
    # Display game stats with dynamic colors for remaining attempts
    attempts_color = Colors.GREEN if wrong_guesses < 3 else (Colors.YELLOW if wrong_guesses < 5 else Colors.RED)
    print(f"\n{Colors.BOLD}Remaining Attempts: {attempts_color}{6 - wrong_guesses}{Colors.RESET}")
    
    if guessed_letters:
        # Sort and format the guessed letters for better readability
        formatted_guesses = ", ".join(sorted(guessed_letters))
        print(f"{Colors.BOLD}Guessed Letters:  {Colors.BLUE}{formatted_guesses}{Colors.RESET}")
    else:
        print(f"{Colors.BOLD}Guessed Letters:  {Colors.BLUE}None yet{Colors.RESET}")
    
    print(f"\n{Colors.CYAN}" + "=" * 50 + f"{Colors.RESET}")

def get_player_guess(guessed_letters):
    """Prompts the player for a valid letter guess."""
    while True:
        guess = input(f"\n{Colors.BOLD}Enter a letter to guess:{Colors.RESET} ").upper().strip()
        
        # Validate the input
        if len(guess) != 1:
            print(f"{Colors.RED}Invalid input! Please enter exactly ONE letter.{Colors.RESET}")
        elif not guess.isalpha():
            print(f"{Colors.RED}Invalid input! Please enter a LETTER from A to Z.{Colors.RESET}")
        elif guess in guessed_letters:
            print(f"{Colors.YELLOW}You already guessed '{guess}'. Try a different letter!{Colors.RESET}")
        else:
            return guess

def play_single_game():
    """Handles the logic for a single round of Hangman."""
    word = random.choice(WORDS)
    guessed_letters = set()
    wrong_guesses = 0
    
    # Game loop
    while wrong_guesses < 6:
        display_game_state(word, guessed_letters, wrong_guesses)
        
        # Check for win condition before taking the next guess
        if all(letter in guessed_letters for letter in word):
            print(f"\n{Colors.GREEN}🎉 CONGRATULATIONS! You guessed the word correctly! 🎉{Colors.RESET}")
            print(f"{Colors.BOLD}The word was: {Colors.CYAN}{word}{Colors.RESET}\n")
            return
            
        guess = get_player_guess(guessed_letters)
        guessed_letters.add(guess)
        
        if guess in word:
            # Correct guess
            input(f"\n{Colors.GREEN}Good job! '{guess}' is in the word.{Colors.RESET} (Press Enter to continue)")
        else:
            # Incorrect guess
            wrong_guesses += 1
            input(f"\n{Colors.RED}Sorry! '{guess}' is not in the word.{Colors.RESET} (Press Enter to continue)")
            
    # If the loop finishes, the player reached 6 wrong guesses and lost
    display_game_state(word, guessed_letters, wrong_guesses)
    print(f"\n{Colors.RED}💀 GAME OVER! You've run out of attempts! 💀{Colors.RESET}")
    print(f"{Colors.BOLD}The correct word was: {Colors.CYAN}{word}{Colors.RESET}\n")

def main():
    """Main function to handle the game loop and replayability."""
    print_welcome_screen()
    
    while True:
        play_single_game()
        
        # Ask to play again
        while True:
            play_again = input(f"\n{Colors.BOLD}Would you like to play again? (Y/N):{Colors.RESET} ").strip().upper()
            if play_again in ['Y', 'N']:
                break
            print(f"{Colors.RED}Invalid input. Please enter 'Y' for Yes or 'N' for No.{Colors.RESET}")
            
        if play_again == 'N':
            print(f"\n{Colors.HEADER}Thank you for playing Hangman! Goodbye!{Colors.RESET}\n")
            break

if __name__ == "__main__":
    # Handle KeyboardInterrupt gracefully
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}Game interrupted by user. Exiting gracefully...{Colors.RESET}")
        sys.exit(0)
