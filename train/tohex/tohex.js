// BigInt(s).toString(16) даёт запись числа в шестнадцатеричной системе без ведущих нулей
// (для 0 — "0") строчными буквами a-f, toUpperCase() делает их заглавными. BigInt нужен,
// потому что Number точен только до 2^53, а N до 10^18. Без встроенной функции: делим на 16,
// остатки 0..15 (цифры 0-9 и буквы A-F) — цифры справа налево.
// Время O(K * log N), K — количество чисел; читаем числа до конца ввода.
const nums = require('fs').readFileSync(0, 'utf8').split(/\s+/).filter(x => x.length > 0);
console.log(nums.map(x => BigInt(x).toString(16).toUpperCase()).join('\n'));
