def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    return a / b
A, B = map(int, input("Enter two numbers: ").split())
print("Addition:", add(A, B))
print("Subtraction:", subtract(A, B))
print("Multiplication:", multiply(A, B))
print("Division:", divide(A, B))

