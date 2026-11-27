import random
all_damage = 0
print("летсгоу")

while True:

    kub1 = random.randint(1, 20)
    kub2 = random.randint(1, 20)

    print('кубик1:', kub1)
    print('кубик2:', kub2)
   
    if kub1 == 20:
        if kub2 == 20:
            print('дракон побежден')
            damage = (kub1 + kub2) * 2

        else:
            damage = kub1 + kub2
            print('урон:', damage)

    elif kub1 == 1:
        if kub2 == 1:
            print('проигрыш!!!!!')
            damage = 0
        else:
            damage = kub1 + kub2
            print('урон:', damage)

    all_damage = all_damage + damage

    otvet = input('бросить еще (да/нет): ')

    if otvet == 'нет':
        break
print('ваш урон:', all_damage)
