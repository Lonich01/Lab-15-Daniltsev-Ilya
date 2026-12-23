# ЗАДАНИЕ 1
def delenie(a,b):
    try:
        return a/b
    except ZeroDivisionError:
        print("Деление на ноль невозможно")

a=float(input("Введите первое число: "))
b=float(input("Введите второе число: "))
c=delenie(a,b)
if c is not None:
    print("Результат:",c)


# ЗАДАНИЕ 2
try:
    a=float(input("Введите число: "))
except ValueError:
    print("Ошибка: введен текст, а не число")
else:
    print("Квадрат числа:",a**2)


# ЗАДАНИЕ 3
try:
    a=open("data.txt","r")
    print(a.read())
    a.close()
except FileNotFoundError:
    print("Файл не найден")


# ЗАДАНИЕ 4
a=[10,20,30,40,50]
try:
    b=int(input("Введите индекс списка: "))
    print("Элемент списка:",a[b])
except IndexError:
    print("Ошибка: такого индекса в списке нет")


# ЗАДАНИЕ 5
a={"a":1,"b":2}
try:
    b=input("Введите ключ: ")
    print("Значение:",a[b])
except KeyError:
    print("Ошибка: такого ключа нет в словаре")


# ЗАДАНИЕ 6
try:
    a=float(input("Введите первое число: "))
    b=float(input("Введите второе число: "))
    c=input("Введите операцию (+,-,*,/): ")
    if c=="+":
        d=a+b
    elif c=="-":
        d=a-b
    elif c=="*":
        d=a*b
    elif c=="/":
        d=a/b
    else:
        raise TypeError("Неизвестная операция")
except ValueError:
    print("Ошибка: необходимо ввести число")
except ZeroDivisionError:
    print("Ошибка: деление на ноль невозможно")
except TypeError:
    print("Ошибка: неизвестная операция")
else:
    print("Результат:",d)


# ЗАДАНИЕ 7
def proverka(a):
    if a<0:
        raise ValueError("Возраст не может быть отрицательным")
    print("Возраст:",a)

try:
    a=int(input("Введите возраст: "))
    proverka(a)
except ValueError as b:
    print("Ошибка:",b)


# ЗАДАНИЕ 8
a=0
while a==0:
    try:
        b=input("Введите целое число: ")
        c=int(b)
    except ValueError:
        print("Ошибка: необходимо ввести целое число")
    else:
        a=1
        print("Полученное число:",c)
