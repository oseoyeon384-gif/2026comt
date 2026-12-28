n = int(input())
k = int(input())

count= 0
for i in range(1, n+1):
    if i % k == 0:
        count = count +1
    
print(count)