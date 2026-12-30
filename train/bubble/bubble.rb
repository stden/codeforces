# Сортируем встроенной сортировкой sort: O(n log n). Пузырёк из условия делает до
# n(n-1)/2 ≈ 1.25·10^7 сравнений при n = 5000: в Ruby это около секунды, а sort короче и быстрее.
nums = STDIN.read.split.map(&:to_i)
n = nums[0]
puts nums[1, n].sort.join(" ")
