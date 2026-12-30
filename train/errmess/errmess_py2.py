# -*- coding: utf-8 -*-
# Стек ожиданий: на дне END (строка должна кончиться), выше для каждой открытой "(" —
# то, что она ждёт: "|" или ")". Символ "(" допустим всегда и кладёт "|". Кроме него
# допустима только вершина стека: "|" меняет её на ")", а ")" и END снимают её;
# другой символ — ошибка "expected ( or <вершина>". Конец строки — символ END
# на позиции n + 1. Время O(n), память O(n).
import sys


def message(s):
    st = ["END"]
    for i, c in enumerate(list(s) + ["END"], 1):
        if c == "(":
            st.append("|")
        elif c != st[-1]:
            return "at position %d: expected ( or %s, found %s" % (i, st[-1], c)
        elif c == "|":
            st[-1] = ")"
        else:
            st.pop()
    return "correct, length = %d" % len(s)


print(message(sys.stdin.read().strip()))
