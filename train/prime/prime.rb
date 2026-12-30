# Решето Эратосфена: s[k] = true, пока число k не вычеркнуто как составное; 0 и 1 не простые.
# Для каждого простого i, i * i <= N, вычёркиваем кратные i, начиная с i * i:
# меньшие кратные уже вычеркнуты меньшими простыми. Невычеркнутые числа — простые.
# Циклы while: они заметно быстрее блоков step и select на 10^7 итераций.
# Время O(N log log N), память O(N).
n = gets.to_i
s = Array.new(n + 1, true)
s[0] = s[1] = false
i = 2
while i * i <= n
  if s[i]
    j = i * i
    while j <= n
      s[j] = false
      j += i
    end
  end
  i += 1
end
ans = []
k = 2
while k <= n
  ans << k if s[k]
  k += 1
end
puts ans.join(" ")
