file = open("text.txt" , "r",encoding='utf-8')#открытие файла
content = file.read()#сохранение в переменную слов
words = content.split()#разделение на слова
print(f"Количество слов в файле: {len(words)}")#вывод