def string():
    #запрос строки
    text = input("Введите строку на русском: ")
    
    # Подсчет длины
    length = len(text)
    
    # Гласные и согласные русского алфавита
    vow = "аеёиоуыэюя"
    con = "бвгджзйклмнпрстфхцчшщ"
    #счетчики
    vow_count = 0
    con_count = 0
    #цикл
    for char in text:
        if char in vow:
            vow_count += 1
        elif char in con:
            con_count += 1
    #выводы
    print("Длина строки:" , length )
    print("Количество гласных:" , vow_count)
    print("Количество согласных:" ,con_count)


string()