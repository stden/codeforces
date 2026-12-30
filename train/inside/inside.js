// Смотрим на многоугольник из вершины p0: диагонали p0 p[i] режут его на треугольники-«веер».
// Если точка q вне угла при p0 (правее луча p0→p1 или левее луча p0→p[n-1]) — она снаружи.
// Если внутри угла, бинпоиском по знаку векторного произведения находим угол веера
// между p[lo] и p[hi] = p[lo+1], куда попала q, и сравниваем q со стороной p[lo]p[hi]:
// снаружи, на стороне или внутри. Точка внутри треугольника, но на крайнем луче p0→p1
// или p0→p[n-1], лежит на границе. Обход заранее делаем против часовой стрелки.
// Всё в целых числах: координаты до 10^7, произведения до 8·10^14 < 2^53 — число JS хранит их точно.
// Время O(N + K log N).
const v = require('fs').readFileSync(0, 'utf8').split(/\s+/).filter(s => s.length > 0).map(Number);
const n = v[0];
const x0 = v[1], y0 = v[2];
let x = [], y = [];
for (let i = 0; i < n; i++) {  // координаты вершин относительно p0
    x.push(v[1 + 2 * i] - x0);
    y.push(v[2 + 2 * i] - y0);
}
if (x[1] * y[2] - y[1] * x[2] < 0) {  // обход по часовой стрелке: разворачиваем, p0 остаётся первой
    x = [x[0], ...x.slice(1).reverse()];
    y = [y[0], ...y.slice(1).reverse()];
}
const k = v[2 * n + 1];
const ans = [];
for (let t = 0; t < k; t++) {
    const a = v[2 * n + 2 + 2 * t] - x0;  // q относительно p0
    const b = v[2 * n + 3 + 2 * t] - y0;
    const c1 = x[1] * b - y[1] * a;  // > 0: q левее луча p0→p1
    const c2 = x[n - 1] * b - y[n - 1] * a;  // < 0: q правее луча p0→p[n-1]
    if (c1 < 0 || c2 > 0) {
        ans.push('OUTSIDE');
        continue;
    }
    let lo = 1, hi = n - 1;
    while (hi - lo > 1) {
        const mid = (lo + hi) >> 1;
        if (x[mid] * b - y[mid] * a >= 0) lo = mid;
        else hi = mid;
    }
    const c = (x[hi] - x[lo]) * (b - y[lo]) - (y[hi] - y[lo]) * (a - x[lo]);
    if (c < 0) ans.push('OUTSIDE');
    else if (c === 0 || c1 === 0 || c2 === 0) ans.push('BORDER');
    else ans.push('INSIDE');
}
console.log(ans.join('\n'));
