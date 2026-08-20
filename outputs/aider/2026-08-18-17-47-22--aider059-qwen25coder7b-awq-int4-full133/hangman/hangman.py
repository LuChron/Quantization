# Game status categories
# Change the values as you see fit
STATUS_WIN = 'win'
STATUS_LOSE = 'lose'
STATUS_ONGOING = 'ongoing'


class Hangman:
    def __init__(self, word):
        self.word = word.lower()
        self.remaining_guesses = 9
        self.guessed_letters = set()
        self.status = STATUS_ONGOING

    def guess(self, char):
        if self.status != STATUS_ONGOING:
            if self.status == STATUS_WIN:
                return
            else:
                raise ValueError("The game has already ended.")

        char = char.lower()

        if char in self.guessed_letters:
            return

        self.guessed_letters.add(char)

        if char in self.word:
            if all(letter in self.guessed_letters for letter in self.word):
                self.status = STATUS_WIN
        else:
            self.remaining_guesses -= 1
            if self.remaining_guesses == 0:
                self.status = STATUS_LOSE

    def get_masked_word(self):
        return ''.join([char if char in self.guessed_letters else '_' for char in self.word])

    def get_status(self):
        return self.status
