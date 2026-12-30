// Разбираем случаи от общего к частному, всё в целых числах.
// 1. Ломаная самопересекающаяся, если пересекаются стороны AB и CD или стороны BC и DA.
// 2. Без самопересечений четырёхугольник выпуклый, если и только если пересекаются диагонали AC и BD.
// 3. У выпуклого считаем пары параллельных противоположных сторон: 0 — выпуклый, 1 — трапеция,
//    2 — параллелограмм. У него противоположные стороны равны, а соседние углы дают в сумме 180°,
//    поэтому квадрат, ромб и прямоугольник различаем по |AB| = |BC| и прямому углу B.
// Параллельность — косое произведение 0, перпендикулярность — скалярное 0, длины — в квадратах.
// Числа до 80 000 по модулю: в double они точные. Время O(1).

// Вектор из точки p в точку q; точка и вектор — массивы [x, y].
const vec = (p, q) => [q[0] - p[0], q[1] - p[1]];
// Косое произведение: 0 — векторы параллельны, знак — в какую сторону поворот от u к v.
const cross = (u, v) => u[0] * v[1] - u[1] * v[0];
// Скалярное произведение: 0 — векторы перпендикулярны; dot(u, u) — квадрат длины.
const dot = (u, v) => u[0] * v[0] + u[1] * v[1];
// Точка r слева от прямой pq (на самой прямой её нет: никакие три точки не на одной прямой).
const left = (p, q, r) => cross(vec(p, q), vec(p, r)) > 0;
// Отрезки pq и rs пересекаются: r и s по разные стороны от прямой pq, а p и q — от прямой rs.
const meet = (p, q, r, s) => left(p, q, r) !== left(p, q, s) && left(r, s, p) !== left(r, s, q);

const x = require('fs').readFileSync(0, 'utf8').split(/\s+/).filter(t => t.length > 0).map(Number);
const [a, b, c, d] = [[x[0], x[1]], [x[2], x[3]], [x[4], x[5]], [x[6], x[7]]];
const [ab, bc, cd, da] = [vec(a, b), vec(b, c), vec(c, d), vec(d, a)];
const par = (cross(ab, cd) === 0) + (cross(bc, da) === 0);
const eq = dot(ab, ab) === dot(bc, bc);
const rt = dot(ab, bc) === 0;
let ans;
if (meet(a, b, c, d) || meet(b, c, d, a)) ans = 'self-intersecting polyline';
else if (!meet(a, c, b, d)) ans = 'non-convex polygon';
else if (par === 0) ans = 'convex polygon';
else if (par === 1) ans = 'trapezoid';
else if (eq && rt) ans = 'square';
else if (eq) ans = 'rhombus';
else if (rt) ans = 'rectangle';
else ans = 'parallelogram';
console.log(ans);
