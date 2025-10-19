from random import randint as rand

num = rand(0,100)
print('Угалай число от 1 до 100')

while True:
    guess = int(input('Введите число:'))
    if(guess == num):
        print('Вы угадали число!')
        break
    elif(guess>num):
        print('загаданное число меньше вашего')
    elif(guess<num):
        print('загаданное число больше вашего')