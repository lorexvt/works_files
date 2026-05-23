try:
    with open('resource/file1.txt', 'r') as f1:
        file1 = f1.read()
    
    with open('resource/file2.txt', 'r') as f2:
        file2 = f2.read()
    
    with open('resource/file3.txt', 'r') as f3:
        file3 = f3.read()
    
    with open('resource/combined.txt', 'w') as combined:
        combined.write("=== Содержимое file1.txt ===\n")
        combined.write(file1)
        if file1[-1] != '\n':
            combined.write('\n')
        
        combined.write("=== Содержимое file2.txt ===\n")
        combined.write(file2)
        if file2[-1] != '\n':
            combined.write('\n')
        
        combined.write("=== Содержимое file3.txt ===\n")
        combined.write(file3)
    
    print("Файлы объединены в combined.txt")

except FileNotFoundError as e:
    print(f"Ошибка: Файл не найден - {e}")
except Exception as e:
    print(f"Произошла ошибка: {e}")