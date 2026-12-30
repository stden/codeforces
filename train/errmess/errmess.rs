// Стек ожиданий: на дне END (строка должна кончиться), выше для каждой открытой "(" —
// то, что она ждёт: "|" или ")". Символ "(" допустим всегда и кладёт "|". Кроме него
// допустима только вершина стека: "|" меняет её на ")", а ")" и END снимают её;
// другой символ — ошибка "expected ( or <вершина>". Конец строки — символ END
// на позиции n + 1. Время O(n), память O(n).
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let s = input.trim();
    let n = s.len();
    let mut st = Vec::with_capacity(n + 1); // в стеке END и не больше n символов "|" или ")"
    st.push("END");
    for i in 0..=n {
        let c = if i < n { &s[i..i + 1] } else { "END" };
        let top = *st.last().unwrap();
        if c == "(" {
            st.push("|");
        } else if c != top {
            println!("at position {}: expected ( or {}, found {}", i + 1, top, c);
            return;
        } else if c == "|" {
            *st.last_mut().unwrap() = ")";
        } else {
            st.pop();
        }
    }
    println!("correct, length = {}", n);
}
