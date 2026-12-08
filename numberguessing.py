import random
attempts = 0
com_gen = random.randrange(1,100)
while True:
    human_gen = int(input('Guess a number: '))
    attempts = attempts + 1
    if human_gen == com_gen:
     print('Yeah you win!...')
     print('Number of attempts',attempts)
     break
    elif (human_gen > com_gen):
     print("too high")
    elif (human_gen < com_gen):
     print("too low")
    else:
     print('Wrong choose..')

