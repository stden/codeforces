// Идея: числа и их сумма доходят до 2^63 - 1, а Number точен только до 2^53,
// поэтому читаем и складываем BigInt — целые без ограничения размера. String()
// печатает BigInt без суффикса n. Время O(1), память O(1).
const [a, b] = require('fs').readFileSync(0, 'utf8').trim().split(/\s+/).map(BigInt);
console.log(String(a + b));
