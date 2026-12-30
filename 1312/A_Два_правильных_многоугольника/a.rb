nums = STDIN.read.split.map(&:to_i)
t = nums[0]
ans = Array.new(t) do |i|
  # Вершины m-угольника — каждая (n / m)-я вершина n-угольника, значит, n должно делиться на m.
  nums[1 + 2 * i] % nums[2 + 2 * i] == 0 ? "YES" : "NO"
end
puts ans
