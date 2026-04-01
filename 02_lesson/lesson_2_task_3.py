import math

def ceil_mul(side):
    return math.ceil(side * side)

a = float(input('Введите сторону квадрата: '))

print(f'Округленная в большую сторону сумма - {ceil_mul(a)}')