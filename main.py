import random


def func():
    a = int(input("Введіть найменше число: "))
    b = int(input("Введіть найбільше число: "))

    x = random.randint(a, b)
    return x


num = func()
print("Випадкове число:", num)