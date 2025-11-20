import math
A = int(input())
sqrt_A = int(math.sqrt(A))
if sqrt_A * sqrt_A == A:
    print(sqrt_A)
else:
    print(-1)
