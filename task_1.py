try:
    with open("input.txt", 'r') as file:
        text = file.read()

    lines = text.split('\n')
    
    if lines[-1] == '':
        lines = lines[:-1]
    
    line_count = len(lines)
    
    word_count = 0
    for line in lines:
        words = line.split()
        word_count += len(words)
    
    with open("statistics.txt", 'w') as result_file:
        result_file.write(f"Количество строк: {line_count}\n")
        result_file.write(f"Количество слов: {word_count}\n")
    
    print(f"Найдено строк: {line_count}, слов: {word_count}")

except FileNotFoundError:
    print("Ошибка: Файл input.txt не найден")
except Exception as e:
    print(f"Произошла ошибка: {e}")