eror = 0
cor = 0

while eror < 3:
    a = int(input("Введите число "))
    b = int(input("Введите число "))
    ans = int(input(f"{a} + {b} = "))

    if ans == (a+b):
        print("Правильно!")
        cor += 1
    else:
        print("Ответ неверный")
        eror += 1

print(f"Игра окончена. Правильных ответов: {cor}")
