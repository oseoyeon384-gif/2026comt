a = float(input("첫 번째 값 입력: "))
b = float(input("두 번째 값 입력: "))
c = float(input("세 번째 값 입력: "))
square = a ** 2
rectangle = a * b
triangle = b * c / 2
parallelogram = b * c
trapezoid = c * (a + b) / 2
box = 2*a*b + 2*a*c + 2*b*c
cube = 6 * a ** 2
ring = 3.14 * (c ** 2 - a ** 2)
print("Square의 한변의 길이는 {}이고, 넓이는 {}".format(a, square))
print("Rectangle의 가로 {}, 세로 {}이고, 넓이는 {}".format(a, b, rectangle))
print("Triangle의 밑변 {}, 높이 {}이고, 넓이는 {}".format(b, c, triangle))
print("Parallelogram의 밑변 {}, 높이 {}이고, 넓이는 {}".format(b, c, parallelogram))
print("Trapezoid의 윗변 {}, 아랫변 {}, 높이 {}이고, 넓이는 {}".format(a, b, c, trapezoid))
print("Rectangular Box의 세 변 {}, {}, {}이고, 넓이는 {}".format(a, b, c, box))
print("Cube의 한변의 길이는 {}이고, 넓이는 {}".format(a, cube))
print("Circular Ring의 바깥 반지름 {}, 안쪽 반지름 {}이고, 넓이는 {}".format(c, a, ring))
