num = int(input("Введите число "))
k = 1
for i in range(0, num + 1):
    if i % 2 == 0:
        print(f"{k}-ое чётное число: {i}")
        k+=1
    