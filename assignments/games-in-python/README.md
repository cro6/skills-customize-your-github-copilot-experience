
# 📘 Assignment: Hangman Game

## 🎯 Objective

Build the classic word-guessing game Hangman using Python strings, loops, conditionals, random selection, and user input.

## 📝 Tasks

### 🛠️ Set Up the Game

#### Description
Create a Python program that selects a hidden word and prepares the game state for the player.

#### Requirements
Completed program should:

- Include a predefined list of at least five words
- Randomly select one word from the list
- Track the number of incorrect guesses remaining
- Display the word as underscores with one underscore for each letter
- Convert all guesses to lowercase

### 🛠️ Process Player Guesses

#### Description
Write a game loop that accepts letters from the player and updates the displayed word and remaining attempts.

#### Requirements
Completed program should:

- Ask the player to guess one letter at a time
- Reveal every matching letter in the hidden word
- Display the player's progress in underscore format, such as `_ a _ g _ a _`
- Decrease the remaining attempts when a letter is incorrect
- Ignore or reject guesses that are not one alphabetic letter
- Avoid counting repeated letters as a new incorrect guess

### 🛠️ End the Game

#### Description
Finish the game by detecting wins and losses and displaying a clear result.

#### Requirements
Completed program should:

- Continue until the entire word is guessed or no attempts remain
- Display a win message and the hidden word when the player succeeds
- Display a lose message and reveal the hidden word when the player loses
- Show the player's remaining incorrect guesses when each guess is processed
