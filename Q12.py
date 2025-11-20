import math
def pythagoras_theorem(a, b):
    return math.sqrt(a**2 + b**2)
A, B = map(int, input().split())
hypotenuse = pythagoras_theorem(A, B)
print(hypotenuse)
