num = input('세자리 이진수 입력')
num = int (num)
part100 = num // 100 * 4
part10 = num // 10 % 10 * 2
part1 = num % 10 * 1
print(part100+ part10+ part1)