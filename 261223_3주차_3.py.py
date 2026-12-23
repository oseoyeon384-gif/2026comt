# CT 문제정의
# n*n*n 큐브의 보이는 면에 붙일 스티커 개수 찾기

# 핵심 아이디어
# 한 면에는 스티커가 n*n개 있다
# 큐브의 바깥 면은 6개다
# 필요한 스티커 = n*n*6

n = int(input("n*n*n에서 n의 값 입력:"))

total = n * n * n
all_faces = total * 6
visible = n * n * 6
hidden = all_faces - visible

print("{}*{}*{} 로 구성된 큐브의 전체 개수는 {}개 입니다.".format(n, n, n, total))
print("{}*{}*{} 로 구성된 큐브의 전체 조각의 면수는 {}개 입니다.".format(n, n, n, all_faces))
print("{}*{}*{} 로 구성된 큐브의 숨겨진 조각의 면수는 {}개 입니다.".format(n, n, n, hidden))
print("{}*{}*{} 로 구성된 큐브의 보이는 면에 스티커를 붙이기 위한 스티커 개수는 {}개 입니다.".format(n, n, n, visible))