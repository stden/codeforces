// Стек ожиданий: на дне END (строка должна кончиться), выше для каждой открытой "(" —
// то, что она ждёт: "|" или ")". Символ "(" допустим всегда и кладёт "|". Кроме него
// допустима только вершина стека: "|" меняет её на ")", а ")" и END снимают её;
// другой символ — ошибка "expected ( or <вершина>". Конец строки — символ END
// на позиции n + 1. Время O(n), память O(n).
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.util.ArrayDeque;

public class Main {
    public static void main(String[] args) throws Exception {
        String s = new BufferedReader(new InputStreamReader(System.in)).readLine().trim();
        ArrayDeque<String> st = new ArrayDeque<>();
        st.push("END");
        for (int i = 0; i <= s.length(); i++) {
            String c = i < s.length() ? s.substring(i, i + 1) : "END";
            if (c.equals("(")) {
                st.push("|");
            } else if (!c.equals(st.peek())) {
                System.out.println("at position " + (i + 1) + ": expected ( or " + st.peek() + ", found " + c);
                return;
            } else if (c.equals("|")) {
                st.pop();
                st.push(")");
            } else {
                st.pop();
            }
        }
        System.out.println("correct, length = " + s.length());
    }
}
