def find_unique_words():

    try:
        with open('text.txt', 'r', encoding='utf-8') as file:
            text = file.read()
    except :
        print("Файл не найден!")
        return
    

    words = text.split()
    clean_words = []
    
    for word in words:

        clean_word = word.strip('.,').lower()
        if clean_word:  # проверяем, что слово есть
            clean_words.append(clean_word)
    
    # Получаем уникальные слова
    unique_words = set(clean_words)
    
    # Записываем в новый файл
    with open('output.txt', 'w', encoding='utf-8') as output_file:
            output_file.write(word + '\n')
    
    print(f"Найдено {len(unique_words)} уникальных слов")


# Запуск программы
find_unique_words()