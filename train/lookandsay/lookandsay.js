const tok = require('fs').readFileSync(0, 'utf8').split(/\s+/).filter(w => w.length > 0);
let s = tok[0];
const n = Number(tok[1]);
// Следующий член — «прочтение» предыдущего: идём по группам одинаковых цифр подряд
// и для каждой группы пишем её длину, затем саму цифру.
// Длина члена растёт примерно в 1.3 раза за шаг, 30-й член — до 5162 цифр.
// Сложность O(суммарной длины всех членов).
console.log(s);
for (let k = 1; k < n; k++) {
    const t = [];
    let i = 0;
    while (i < s.length) {
        let j = i;
        while (j < s.length && s[j] === s[i]) j++;
        t.push(String(j - i) + s[i]); // группа s[i..j-1]: длина и цифра
        i = j;
    }
    s = t.join('');
    console.log(s);
}
