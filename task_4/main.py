#Мозалевский Глеб
# Ввод списка строк от пользователя
strings_input = input("Введите строки через запятую: ")
strings = [s.strip() for s in strings_input.split(',')]

# Генератор списка - каждая строка повторяется 3 раза
tripled_strings = [s * 3 for s in strings]

# Вывод результата
print(f"Исходный список: {strings}")
print(f"Строки повторенные 3 раза: {tripled_strings}")
