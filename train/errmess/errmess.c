/* Стек ожиданий: на дне END (строка должна кончиться), выше для каждой открытой "(" —
   то, что она ждёт: "|" или ")". Символ "(" допустим всегда и кладёт "|". Кроме него
   допустима только вершина стека: "|" меняет её на ")", а ")" и END снимают её;
   другой символ — ошибка "expected ( or <вершина>". Конец строки — символ END
   на позиции n + 1 (в C это нулевой символ s[n]). Время O(n), память O(n). */
#include <stdio.h>
#include <string.h>

/* Как символ пишется в сообщении: нулевой символ (конец строки) — это END. */
const char *name(char c) {
    return c == '|' ? "|" : c == ')' ? ")" : "END";
}

int main(void) {
    char s[100] = "", st[100];
    int n, i, k = 0;
    scanf("%99s", s);
    n = (int)strlen(s);
    st[k++] = 0; /* на дне стека END */
    for (i = 0; i <= n; i++) {
        if (s[i] == '(')
            st[k++] = '|';
        else if (s[i] != st[k - 1]) {
            printf("at position %d: expected ( or %s, found %s\n", i + 1, name(st[k - 1]), name(s[i]));
            return 0;
        } else if (s[i] == '|')
            st[k - 1] = ')';
        else
            k--;
    }
    printf("correct, length = %d\n", n);
    return 0;
}
