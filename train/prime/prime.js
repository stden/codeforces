// Решето Эратосфена: s[k] = 1, пока число k не вычеркнуто как составное; 0 и 1 не простые.
// Для каждого простого i, i * i <= N, вычёркиваем кратные i, начиная с i * i:
// меньшие кратные уже вычеркнуты меньшими простыми. Невычеркнутые числа — простые.
// Время O(N log log N), память O(N): 10^7 байт.
const n = Number(require('fs').readFileSync(0, 'utf8').trim());
const s = new Uint8Array(n + 1).fill(1);
s[0] = s[1] = 0;
for (let i = 2; i * i <= n; i++) {
    if (s[i]) {
        for (let j = i * i; j <= n; j += i) s[j] = 0;
    }
}
const ans = [];
for (let k = 2; k <= n; k++) {
    if (s[k]) ans.push(k);
}
console.log(ans.join(' '));
