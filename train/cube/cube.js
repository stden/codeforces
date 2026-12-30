// Ход ставит одну из нулевых координат в единицу, то есть добавляет бит к номеру вершины.
// Значит, в вершину v можно прийти только из v без одного бита, а у такой вершины номер меньше.
// f[v] — лучшая сумма на пути из 0 в v; считаем вершины по возрастанию номера.
// Сложность O(2^N * N), память O(2^N).
const nums = require('fs').readFileSync(0, 'utf8').split(/\s+/).filter(x => x.length > 0).map(Number);
const n = nums[0];
const m = 1 << n;
const c = nums.slice(1, 1 + m);
const f = [c[0]];
for (let v = 1; v < m; v++) {
    let best = 0;
    for (let j = 0; j < n; j++)
        if (v & (1 << j)) best = Math.max(best, f[v ^ (1 << j)]);
    f[v] = c[v] + best;
}
console.log(f[m - 1]);
