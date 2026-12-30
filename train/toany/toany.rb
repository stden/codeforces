# Делим n на b: остаток — младшая цифра (10..35 пишем буквами A..Z), частное переводим дальше.
# Цикл с проверкой в конце (break) при n = 0 выполнится один раз и даст "0".
# Пары «n b» читаем до конца ввода. Время O(K * log N), K — количество строк.
DIG = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
nums = STDIN.read.split.map(&:to_i)
ans = nums.each_slice(2).map do |n, b|
  s = ''
  loop do
    s = DIG[n % b] + s
    n /= b
    break if n == 0
  end
  s
end
puts ans
