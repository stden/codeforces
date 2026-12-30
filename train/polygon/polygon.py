# Идея: многоугольник простой, поэтому он выпуклый, если во всех вершинах он
# поворачивает в одну сторону. Поворот в вершине b между рёбрами a->b и b->c —
# знак векторного произведения (b - a) x (c - b): плюс — налево, минус — направо,
# ноль — три точки на одной прямой, такой поворот пропускаем. Вершины обходим
# по кругу: после последней снова идут первые. Ответ NO, если встретились
# повороты в обе стороны. Время O(n), память O(n).
with open("polygon.in") as f:
    data = f.read().split()
n = int(data[0])
x = list(map(int, data[1:2 * n + 1:2]))
y = list(map(int, data[2:2 * n + 2:2]))
left = right = False
for i in range(n):
    j, k = (i + 1) % n, (i + 2) % n
    # Векторное произведение рёбер i->j и j->k: поворот в вершине j.
    cr = (x[j] - x[i]) * (y[k] - y[j]) - (y[j] - y[i]) * (x[k] - x[j])
    if cr > 0:
        left = True
    if cr < 0:
        right = True
with open("polygon.out", "w") as f:
    print("NO" if left and right else "YES", file=f)
