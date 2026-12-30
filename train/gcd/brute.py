# Эталон по определению: перебираем d от min(a, b) вниз до первого,
# на которое делятся оба числа.
a, b = map(int, input().split())
d = min(a, b)
while a % d != 0 or b % d != 0:
    d -= 1
print(d)
