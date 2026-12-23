code = input("2진수 입력>> ")

a = int(code[0])
b = int(code[1])
c = int(code[2])
d = int(code[4])
e = int(code[5])

result = a * 4 + b * 2 + c * 1 + d * 0.5 + e * 0.25
print("변환된 10진수 :", result)