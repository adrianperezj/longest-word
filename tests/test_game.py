from longest_word.game import Game

class TestGame:
    def test_game_initialization(self):
        # Setup
        new_game = Game()

    def test_valid_word(self):
        new_game = Game()
        new_game.grid = ['O', 'Q', 'U', 'W', 'R', 'B', 'A', 'Z', 'E']

        # Exercise
        result = new_game.is_valid('BAROQUE')

        # Verify
        assert result is True

    def test_invalid_word_not_in_grid(self):
        # Setup
        new_game = Game()
        new_game.grid = ['O', 'Q', 'U', 'W', 'R', 'B', 'A', 'Z', 'E']

        # Exercise
        result = new_game.is_valid('PYTHON')

        assert result is False

    def test_invalid_word_too_many_letters(self):
        # Setup
        new_game = Game()
        new_game.grid = ['A', 'A', 'A', 'B', 'C', 'D', 'E', 'F', 'G']

        # Exercise
        result = new_game.is_valid('AAAA') # sólo hay 3 A's en el grid

        assert result is False

    def test_empty_word(self):
        # Setup
        new_game = Game()
        new_game.grid = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I']

        # Exercise
        result = new_game.is_valid('')

        assert result is False

    def test_unknwon_word_is_invalid(self):
        new_game = Game()
        new_game.grid = list('KWIENFUQW') # Force the grid to test case:
        assert new_game.is_valid('FEUN') is False

    
