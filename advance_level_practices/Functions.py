from advance_level_practices.practices import fibonacci_iterative

n = int(input("enter a num: "))
result = fibonacci_iterative(n - 1)+fibonacci_iterative(n - 2)
print("result", result)