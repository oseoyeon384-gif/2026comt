import random

age = int(input('나이: '))
isP = input('보호자 동반 (예/아니오): ')

if age >= 16:
    print('야간 대여 가능')
    coin = random.choice(['앞면', '뒷면'])
     
    print(coin)
    if coin == '앞면':
        print('당첨. 대여료 무료')
    else:
        print('꽝. 대여료 1000원')

     
if age < 10:
    print('야간 대여 불가')
    
if 15 >= age >= 10 and isP == '예':
    print('야간 대여 가능')
if 15 >= age >= 10 and isP != '예':
    print('야간 대여 불가능')