A, B = map(int, input().split())
result = 1
for _ in range(B):
    result *= A
print(result)
