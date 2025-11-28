from game import Game

class TestGame:
    def test_game_initialization(self):
        new_game = Game()

        grid = new_game.grid

        assert isinstance(grid, list)
        assert len(grid) == 9
        assert all(letter in string.ascii_uppercase for letter in grid)
