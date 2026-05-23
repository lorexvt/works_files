try:
    with open('resource/words.txt', 'r') as file:
        words = file.read()
    
    words_with_newline = words.split('\n')
    
    clean_words = []
    i = 0

    while i < len(words_with_newline):
        word = words_with_newline[i].strip()
        if word != '':
            clean_words.append(word)
        i += 1
    
    print("Список слов:", clean_words)
    
    sorted_alphabetically = clean_words[:]
    i = 0

    while i < len(sorted_alphabetically) - 1:
        j = 0
        while j < len(sorted_alphabetically) - 1 - i:
            if sorted_alphabetically[j] > sorted_alphabetically[j + 1]:
                temp = sorted_alphabetically[j]
                sorted_alphabetically[j] = sorted_alphabetically[j + 1]
                sorted_alphabetically[j + 1] = temp
            j += 1
        i += 1
    
    sorted_by_length = clean_words[:]
    i = 0

    while i < len(sorted_by_length) - 1:
        j = 0
        while j < len(sorted_by_length) - 1 - i:
            if len(sorted_by_length[j]) > len(sorted_by_length[j + 1]):
                temp = sorted_by_length[j]
                sorted_by_length[j] = sorted_by_length[j + 1]
                sorted_by_length[j + 1] = temp
            j += 1
        i += 1
    
    sorted_reverse = clean_words[:]
    i = 0

    while i < len(sorted_reverse) - 1:
        j = 0
        while j < len(sorted_reverse) - 1 - i:
            if sorted_reverse[j] < sorted_reverse[j + 1]:
                temp = sorted_reverse[j]
                sorted_reverse[j] = sorted_reverse[j + 1]
                sorted_reverse[j + 1] = temp
            j += 1
        i += 1
    
    print("По алфавиту (A-Z):", sorted_alphabetically)
    print("По длине слова:", sorted_by_length)
    print("В обратном порядке (Z-A):", sorted_reverse)
    
    with open('resource/sorted_alphabetically.txt', 'w') as f:
        i = 0
        while i < len(sorted_alphabetically):
            f.write(sorted_alphabetically[i] + '\n')
            i += 1
    
    with open('resource/sorted_by_length.txt', 'w') as f:
        i = 0
        while i < len(sorted_by_length):
            f.write(sorted_by_length[i] + '\n')
            i += 1
    
    with open('resource/sorted_reverse.txt', 'w') as f:
        i = 0
        while i < len(sorted_reverse):
            f.write(sorted_reverse[i] + '\n')
            i += 1
    
    print("Все файлы сохранены")

except FileNotFoundError:
    print("Ошибка: Файл resource/words.txt не найден")
except Exception as e:
    print(f"Произошла ошибка: {e}")