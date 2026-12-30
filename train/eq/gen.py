import random
import sys
from decimal import Decimal

rng = random.Random(int(sys.argv[1]))
# Один тест: a, b, c с d знаками после точки (d от 0 до 7), по модулю не больше 1000.
# Числа выбираем целыми в единицах 10^-d, поэтому c = a + b получается точно (ответ YES);
# иначе c отличается на 1-2 единицы последнего знака или случайно (ответ NO).
# Маленькие числа нужны для случаев вроде 0.1 + 0.2 = 0.3.
d = rng.randint(0, 7)
lim = 1000 * 10 ** d
top = rng.choice([3, 30, lim])
a = rng.randint(-top, top)
b = rng.randint(max(-top, -lim - a), min(top, lim - a))
c = a + b + rng.choice([0, 0, 0, 1, -1, 2, rng.randint(-lim, lim)])
c = max(-lim, min(lim, c))
print(*(format(Decimal(x).scaleb(-d).normalize(), "f") for x in (a, b, c)))
