// Идея: у a, b, c не больше 3 знаков после точки, поэтому после умножения на 1000
// (с округлением до ближайшего: в double 4096.289 * 1000 = 4096288.99999...)
// они становятся целыми, а корни не меняются. Тогда D = b^2 - 4ac — точное целое
// (до 5*10^14 < 2^53, в Number без потерь), и случаи D < 0, D = 0, D > 0 различаются
// без погрешности.
// Случаи: a = b = 0 — x любое (c = 0) или корней нет; a = 0 — один корень -c/b;
// иначе по знаку D: 0, 1 или 2 корня (-b ± sqrt(D)) / 2a в порядке возрастания.
// Время O(1), память O(1).
const [a, b, c] = require('fs').readFileSync(0, 'utf8').split(/\s+/).filter(x => x.length > 0)
    .map(x => Math.round(Number(x) * 1000));
const d = b * b - 4 * a * c;
let ans;
if (a === 0 && b === 0) {
    ans = c === 0 ? '-1' : '0';
} else if (a === 0) {
    ans = '1 ' + (-c / b).toFixed(10);
} else if (d < 0) {
    ans = '0';
} else if (d === 0) {
    ans = '1 ' + (-b / (2 * a)).toFixed(10);
} else {
    const x1 = (-b - Math.sqrt(d)) / (2 * a);
    const x2 = (-b + Math.sqrt(d)) / (2 * a);
    ans = '2 ' + Math.min(x1, x2).toFixed(10) + ' ' + Math.max(x1, x2).toFixed(10);
}
console.log(ans);
