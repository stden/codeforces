// Стек ожиданий: на дне END (строка должна кончиться), выше для каждой открытой "(" —
// то, что она ждёт: "|" или ")". Символ "(" допустим всегда и кладёт "|". Кроме него
// допустима только вершина стека: "|" меняет её на ")", а ")" и END снимают её;
// другой символ — ошибка "expected ( or <вершина>". Конец строки — символ END
// на позиции n + 1. Время O(n), память O(n).
const s = require('fs').readFileSync(0, 'utf8').trim();
const st = ['END'];
let ans = `correct, length = ${s.length}`;
for (let i = 0; i <= s.length; i++) {
    const c = i < s.length ? s[i] : 'END';
    const top = st[st.length - 1];
    if (c === '(') {
        st.push('|');
    } else if (c !== top) {
        ans = `at position ${i + 1}: expected ( or ${top}, found ${c}`;
        break;
    } else if (c === '|') {
        st[st.length - 1] = ')';
    } else {
        st.pop();
    }
}
console.log(ans);
