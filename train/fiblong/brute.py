import sys

data = sys.stdin.read().split()
# Эталон: рекурсия прямо по определению F_0 = F_1 = 1, F_n = F_(n-1) + F_(n-2); годится только для малых n.


def fib(n):
    return 1 if n < 2 else fib(n - 1) + fib(n - 2)


print(fib(int(data[0])))
