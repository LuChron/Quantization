# Game status categories
# Change the values as you see fit
STATUS_WIN = 'win'
STATUS_LOSE = 'lose'
STATUS_ONGOING = 'ongoing'


class Hangman:
    def __init__(self, word):
        self._word = word.lower()
        self._remaining_guesses = 9
        self._guessed_letters = set()
        self._status = STATUS_ONGOING

    def guess(self, char):
        if self._status != STATUS_ONGOING:
            raise ValueError("The game has already ended.")

        char = char.lower()

        if char in self._guessed_letters:
            return

        self._guessed_letters.add(char)

        if char not in self._word:
            self._remaining_guesses -= 1

        if self._remaining_guesses == 0:
            self._status = STATUS_LOSE
        elif all(letter in self._guessed_letters for letter in self._word):
            self._status = STATUS_WIN

    def get_masked_word(self):
        return ''.join(
            char if char in self._guessed_letters else '_'
            for char in self._word
        )

    def get_status(self):
        return self._status

    def get_remaining_guesses(self):
        return self._remaining_guesses
