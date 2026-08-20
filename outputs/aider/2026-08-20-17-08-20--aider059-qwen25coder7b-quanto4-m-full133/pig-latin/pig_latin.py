def translate(text):
    words = text.split()
    translated_words = []

    for word in words:
        if word.startswith(('xr', 'yt')):
            translated_word = word + 'ay'
        elif word.startswith(('a', 'e', 'i', 'o', 'u')):
            translated_word = word + 'way'
        elif 'qu' in word:
            parts = word.split('qu')
            translated_word = parts[1] + parts[0] + 'ay'
        else:
            # Find the index where the first vowel appears
            for i, char in enumerate(word):
                if char in 'aeiou':
                    translated_word = word[i:] + word[:i] + 'ay'
                    break
            else:
                # If no vowel is found, treat the whole word as consonants
                translated_word = word + 'ay'

        translated_words.append(translated_word)

    return ' '.join(translated_words)
