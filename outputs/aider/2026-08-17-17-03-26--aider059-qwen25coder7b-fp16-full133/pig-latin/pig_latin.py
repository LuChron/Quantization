def translate(text):
    def translate_word(word):
        vowels = "aeiou"
        if word.startswith(('xr', 'yt')) or word[0] in vowels:
            return word + "ay"
        elif "qu" in word:
            parts = word.split("qu")
            return parts[1] + parts[0] + "ay"
        elif len(word) > 1 and word[1] == 'y':
            return word[1:] + word[0] + "ay"
        else:
            for i, char in enumerate(word):
                if char in vowels:
                    return word[i:] + word[:i] + "ay"
            return word + "ay"

    words = text.split()
    translated_words = [translate_word(word) for word in words]
    return ' '.join(translated_words)
