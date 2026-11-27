#factorial
# def factorial(n):
#     num, result = 0, 1
#     for i in range(2, n+1):
#         result *= i
#     print(result)

# n= int(input())
# print(factorial(n))

#fibonacci
# def fibonacci(n):
#     a,b = 0,1
#     res = []
#     for _ in range(n):
#         res.append(a)
#         a,b = b,a+b
#     print(*res)

# n = int(input())
# print(fibonacci(n))


#prime check
def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n% i == 0:
            return False
        i += 1
    return True

n = int(input())
print(is_prime(n))