import random
number = random.randint(10, 99)
attempt = 0

while True:
    chislo = int(input('введите число чтобы угадать '))
    attempt = attempt + 1
    if chislo == number:
        print('МОЛОДЕЦ ТЫ УГАДАЛ')
        print('сколько попыток:', attempt)
        break
    elif chislo < number:
        print('теплее(больше)')
    else:
        print('холоднее(меньше)')
