from math import isqrt

n = int(input("Введите натуральное число n: "))

result = []

for q in range(1, isqrt(n) + 1):
    if n % (q ** 2) == 0 and n % (q ** 3) != 0:
        result.append(q)

if result:
    print("Подходящие значения q:", *result)
else:
    print("Подходящих значений q нет.")
