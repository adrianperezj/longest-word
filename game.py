import random
import string


class Game:
    def __init__(self) -> None:
        """Attribute a random grid of size 9"""
        self.grid = [random.choice(string.ascii_uppercase) for _ in 9] # TODO
        pass

    def is_valid(self, word: str) -> bool:
        """Return True if and only if the word is valid, given the Game's grid"""
        if not word:
            return False

        # Convertir la palabra a mayúsculas

        word = word.upper()

        # Crear una copia del grid para ir "consumiendo" letras
        grid_copy = self.grid.copy()

        # Verificar cada letra de la palabra
        for letter in word:
            if letter in grid_copy:
                grid_copy.remove(letter) # Remover la letra usada
            else:
                return False # La letra no está disponible

        return True
