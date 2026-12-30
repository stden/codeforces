// Пробуем делители d = 2, 3, ... пока d * d <= p: если у p есть делитель, кроме 1 и p,
// то найдётся и делитель не больше sqrt(p). Цикл остановился с d * d > p — делителей нет.
// Единица не простая. Ввод и вывод через файлы prime2.in и prime2.out, как в условии.
// Время O(sqrt(p)): не больше 31 622 шагов при p <= 10^9; память O(1).
const fs = require('fs');
const p = Number(fs.readFileSync('prime2.in', 'utf8').trim());
let d = 2;
while (d * d <= p && p % d !== 0) d++;
fs.writeFileSync('prime2.out', p > 1 && d * d > p ? 'YES\n' : 'NO\n');
