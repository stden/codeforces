# Числа не больше 1000, поэтому сортируем подсчётом: cnt[v] — сколько раз
# встретилось число v, затем выписываем каждое v от 1 до 1000 ровно cnt[v] раз.
# Сложность O(n + 1000). Ввод и вывод — файлы sort.in и sort.out.
nums = File.read("sort.in").split.map(&:to_i)
n = nums[0]
cnt = Array.new(1001, 0)
nums[1..n].each { |x| cnt[x] += 1 }
ans = (1..1000).flat_map { |v| [v] * cnt[v] }
File.write("sort.out", ans.join(" ") + "\n")
