#Мозалевский Глеб
# Ввод списка чисел от пользователя
numbers_input = input("Введите числа через пробел: ")

# Преобразование в список чисел
numbers = [float(x) for x in numbers_input.split()]

# Генератор списка для квадратов
squares = [x**2 for x in numbers]

# Вывод результата
print(f"Исходный список: {numbers}")
print(f"Квадраты чисел: {squares}")
