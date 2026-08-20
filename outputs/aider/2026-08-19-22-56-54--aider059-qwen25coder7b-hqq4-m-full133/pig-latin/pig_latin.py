def translate(text):
    def translate_word(word):
        vowels = 'aeiou'
        if word.startswith(('xr', 'yt')):
            return word + 'ay'
        elif word.startswith('qu'):
            # Find the position of the first vowel after 'qu'
            index = 2
            while index < len(word) and not word[index].isalpha():
                index += 1
            return word[index:] + word[:index] + 'ay'
        elif any(char in vowels for char in word):
            index = next(i for i, char in enumerate(word) if char in vowels)
            return word[index:] + word[:index] + 'ay'
        else:
            index = next(i for i, char in enumerate(word) if char.lower() == 'y')
            return word[index:] + word[:index] + 'ay'

    words = text.split()
    translated_words = [translate_word(word) for word in words]
    return ' '.join(translated_words)
