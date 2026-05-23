word = input("Введите слово: ").strip()

try:
    with open("text.txt", 'r') as file:
        text = file.read()
    
    lines = text.split('\n')
    if lines[-1] == '':
        lines = lines[:-1]
    
    total_count = 0
    line_numbers = []
    
    line_num = 1
    for line in lines:
        words = line.lower().split()
        word_lower = word.lower()
        
        count_in_line = 0
        for w in words:
            if w == word_lower:
                count_in_line += 1
        
        if count_in_line > 0:
            total_count += count_in_line
            line_numbers.append(line_num)
        
        line_num += 1
    
    with open("search_results.txt", 'w') as result_file:
        result_file.write(f"Результат поиска слова: '{word}'\n")
        
        if total_count > 0:
            result_file.write("Слово найдено\n")
            result_file.write(f"Количество вхождений: {total_count}\n")
            result_file.write(f"Строки (номера): {line_numbers}\n")
            print(f"Результат сохранён (найдено {total_count} раз)")
        else:
            result_file.write("Слово не найдено\n")
            print("Слово не найдено ни в одной строке")

except FileNotFoundError:
    print("Ошибка: Файл text.txt не найден")
except Exception as e:
    print(f"Ошибка: {e}")