def translate(text):
    def translate_word(word):
        vowels = "aeiou"
        if word.startswith('xr') or word.startswith('yt'):
            return word + "ay"
        elif "qu" in word:
            index = word.index("qu") + 2
            return word[index:] + word[:index] + "ay"
        elif word[0] == 'y':
            return word[1:] + "way"
        else:
            for i, char in enumerate(word):
                if char in vowels:
                    return word[i:] + word[:i] + "ay"
            return word + "ay"

    words = text.split()
    translated_words = [translate_word(word) for word in words]
    return ' '.join(translated_words)
