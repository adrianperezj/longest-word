# pylint: disable=too-few-public-methods
"""
Module for the Longest Word game.
Provides a Game class to play the longest word game.
"""
import random
import string

class Game:
    """
    Game class for the Longest Word game.
    Generates a random grid of 9 letters and validates player words.
    """
    def __init__(self) -> None:
        """Attribute a random grid of size 9"""
        self.grid = [random.choice(string.ascii_uppercase) for _ in range(9)]

    def is_valid(self, word: str) -> bool:
        """Return True if and only if the word is valid, given the Game's grid"""
        if not word:
            return False

        word = word.upper()
        grid_copy = self.grid.copy()

        for letter in word:
            if letter in grid_copy:
                grid_copy.remove(letter)
            else:
                return False

        return True
