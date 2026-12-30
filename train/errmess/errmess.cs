// Стек ожиданий: на дне END (строка должна кончиться), выше для каждой открытой "(" —
// то, что она ждёт: "|" или ")". Символ "(" допустим всегда и кладёт "|". Кроме него
// допустима только вершина стека: "|" меняет её на ")", а ")" и END снимают её;
// другой символ — ошибка "expected ( or <вершина>". Конец строки — символ END
// на позиции n + 1. Время O(n), память O(n).
using System;
using System.Collections.Generic;

class Program {
    static void Main() {
        string s = Console.In.ReadToEnd().Trim();
        var st = new Stack<string>();
        st.Push("END");
        for (int i = 0; i <= s.Length; i++) {
            string c = i < s.Length ? s.Substring(i, 1) : "END";
            if (c == "(")
                st.Push("|");
            else if (c != st.Peek()) {
                Console.WriteLine("at position {0}: expected ( or {1}, found {2}", i + 1, st.Peek(), c);
                return;
            } else if (c == "|") {
                st.Pop();
                st.Push(")");
            } else
                st.Pop();
        }
        Console.WriteLine("correct, length = {0}", s.Length);
    }
}
