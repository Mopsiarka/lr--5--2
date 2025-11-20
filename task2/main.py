#ввод строк
str1 = input("Введите строку")
str2 = input("введите строку")

def privedenie(str1, str2): 

    # Удаление пробелов и преобразованеи в нижний регистр
    str1 = str1.replace(" ", "").lower()
    str2 = str2.replace(" ", "").lower()
    
    # Сортировка
itog = sorted(str1) == sorted(str2)
if (itog == True):
    print("строки являются аннорамами")
else:
    print("строка не является аннограмом")
