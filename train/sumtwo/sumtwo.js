// Идея: два указателя. i идёт с начала, j с конца массива (он отсортирован).
// Если a[i] + a[j] < x, то a[i] мало даже с самым большим из оставшихся — сдвигаем i.
// Если a[i] + a[j] > x, то a[j] велико даже с самым маленьким — сдвигаем j.
// Индексы могут совпадать (x = a[i] + a[i]), поэтому цикл идёт, пока i <= j.
// Время O(n), память O(n). Сумма до 2·10^9 — числа Number в JS точны до 2^53.
const nums = require('fs').readFileSync(0, 'utf8').split(/\s+/).filter(x => x.length > 0).map(Number);
const n = nums[0], x = nums[1];
const a = nums.slice(2, 2 + n);
let i = 0, j = n - 1;
while (i <= j && a[i] + a[j] !== x) {
    if (a[i] + a[j] < x) i++;
    else j--;
}
console.log(i <= j ? 'YES' : 'NO');
