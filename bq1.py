def square(x):
    return x * x

def apply_function(func, value):
    return func(value)

num = int(input("Enter number: "))

result = apply_function(square, num)

print("Result is:", result)