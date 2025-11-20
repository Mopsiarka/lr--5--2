def count_vowels(): 
    vowels = "аеёиоуыэюя"
    
    text = input("Введите текст: ") #Ввод текста пользователем

    count = 0 #Счетчик
    

    for char in text.lower():#Приводит все буквы к нижнему регистру 
        if char in vowels: #поиск гласных в тексте
            count += 1#пополнение счетчика
    
    print("Общее количество гласных:" , count) #вывод


count_vowels() # запуск функции