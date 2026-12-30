import random

money = int(input('500원을 투입하세요: '))
while money != 500:
    money = int(input('500원을 투입하세요: '))

hit = 0
homerun = 0

for i in range(1, 6):
    swing = int(input('{}회 스윙 위치(1~9): '.format(i)))
    while swing < 1 or swing > 9:
        swing = int(input('1~9만 가능합니다. 다시 입력: '))

    ball = random.randint(1, 9)
    print('투구 위치는 {}이다, 스윙 위치는 {}이다.'.format(ball, swing))

    if ball == swing:
        print('홈런이다.')
        homerun = homerun + 1
    elif ball == swing + 1 or ball == swing - 1:
        print('안타이다.')
        hit = hit + 1
    else:
        print('헛스윙이다.')

print('게임 종료 안타 개수는 {}개이다, 홈런 개수는 {}개이다.'.format(hit, homerun))