import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один тест: n <= 10 различных чисел от 1 до 15 по возрастанию и x от 2 до 30.
# При таких границах ответы YES и NO встречаются примерно поровну, а brute.py работает мгновенно.
n = rng.randint(1, 10)
print(n, rng.randint(2, 30))
print(*sorted(rng.sample(range(1, 16), n)))
