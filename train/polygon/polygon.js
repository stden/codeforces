// Многоугольник простой, поэтому он выпуклый, если во всех вершинах он поворачивает
// в одну сторону. Поворот в вершине b между рёбрами a->b и b->c — знак векторного
// произведения (b - a) x (c - b): плюс — налево, минус — направо, ноль — три точки
// на одной прямой, такой поворот пропускаем. Вершины обходим по кругу. Ответ NO,
// если встретились повороты в обе стороны. Время O(n), память O(n).
const fs = require('fs');
const nums = fs.readFileSync('polygon.in', 'utf8').split(/\s+/).filter(t => t.length > 0).map(Number);
const n = nums[0];
const x = [], y = [];
for (let i = 0; i < n; i++) {
    x.push(nums[1 + 2 * i]);
    y.push(nums[2 + 2 * i]);
}
let left = false, right = false;
for (let i = 0; i < n; i++) {
    const j = (i + 1) % n, k = (i + 2) % n;
    // Векторное произведение рёбер i->j и j->k: поворот в вершине j.
    const cr = (x[j] - x[i]) * (y[k] - y[j]) - (y[j] - y[i]) * (x[k] - x[j]);
    if (cr > 0) left = true;
    if (cr < 0) right = true;
}
fs.writeFileSync('polygon.out', left && right ? 'NO\n' : 'YES\n');
