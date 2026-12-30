# Стек ожиданий: на дне END (строка должна кончиться), выше для каждой открытой "(" —
# то, что она ждёт: "|" или ")". Символ "(" допустим всегда и кладёт "|". Кроме него
# допустима только вершина стека: "|" меняет её на ")", а ")" и END снимают её;
# другой символ — ошибка "expected ( or <вершина>". Конец строки — символ END
# на позиции n + 1. Время O(n), память O(n).
s = STDIN.read.strip
st = ["END"]
ans = "correct, length = #{s.size}"
(s.split("") + ["END"]).each.with_index(1) do |c, i|
  if c == "("
    st << "|"
  elsif c != st[-1]
    ans = "at position #{i}: expected ( or #{st[-1]}, found #{c}"
    break
  elsif c == "|"
    st[-1] = ")"
  else
    st.pop
  end
end
puts ans
