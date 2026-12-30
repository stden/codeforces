import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один вход: t наборов, n от 1 до 8, буквы из первых 6 латинских букв.
t = rng.randint(1, 4)
print(t)
for _ in range(t):
    n = rng.randint(1, 8)
    print(n)
    print("".join(rng.choice("ABCDEF") for _ in range(n)))
