def translate(text):
    def translate_word(word):
        vowels = 'aeiou'
        if word.startswith(('xr', 'yt')) or word[0] in vowels:
            return word + 'ay'
        elif 'qu' in word:
            index = word.index('qu') + 2
            return word[index:] + word[:index] + 'ay'
        else:
            for i, letter in enumerate(word):
                if letter in vowels:
                    return word[i:] + word[:i] + 'ay'
            # Handle the case where 'y' is at the end of a consonant cluster
            if word[-1] == 'y':
                return word[:-1] + 'yay'
            return word + 'ay'

    words = text.split()
    translated_words = [translate_word(word) for word in words]
    return ' '.join(translated_words)
