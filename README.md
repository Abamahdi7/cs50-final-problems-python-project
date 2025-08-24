# Guess the Number
#### Video Demo: prv
#### Description:

"Guess the Number" is a simple Python-based terminal game developed as the final project for CS50P (Introduction to Programming with Python).

The goal of the game is to guess a randomly selected number between 1 and 100. Each time the user makes a guess, the program provides feedback:
- "Too low" if the guess is less than the correct number.
- "Too high" if the guess is more than the correct number.
- "Correct" if the guess is right.

The game counts how many guesses the player used, and if this number is better than the saved high score, it updates the score in a file named `highscore.json`. This way, the game remembers the best performance from previous sessions.

The game uses several top-level functions:

- `generate_number()` – Generates a random number between 1 and 100.
- `get_player_guess()` – Handles user input with validation.
- `check_guess()` – Compares the guess to the target and returns feedback.
- `save_highscore(attempts)` – Saves the best number of attempts to a JSON file.
- `load_highscore()` – Loads the previous high score from the file.
- `main()` – Runs the game loop.

The game uses basic Python features such as conditionals, loops, functions, file I/O, and exception handling.

I also created a separate file called `test_project.py`, where I used the `pytest` framework to test the core logic of the game, especially the `check_guess()` function. This helped ensure that the comparison logic works as expected.

### Files:

- `project.py`: The main game logic.
- `test_project.py`: Tests for core functions using pytest.
- `requirements.txt`: Lists external dependencies (empty in this case).
- `README.md`: Description and documentation of the project.
- `highscore.json`: File created at runtime to store the best score.

### Design Considerations:

While the game is simple, I tried to focus on writing clean, readable, and modular code. I separated each logical part of the game into a function to make testing and maintenance easier.

For example, instead of mixing input logic with processing logic, I separated them into different functions. This makes unit testing much easier and more effective.

Using a JSON file for saving scores was a lightweight solution that didn't require external libraries or databases. It's human-readable and easy to use for such a simple project.

### Conclusion:

This project helped me practice many Python concepts like:
- Functions
- Input validation
- File reading/writing
- Exception handling
- Unit testing with pytest

I'm proud of how it turned out, and I now feel more confident building small but complete Python applications.

Thanks for reviewing my project!
