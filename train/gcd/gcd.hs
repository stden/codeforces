-- Алгоритм Евклида: НОД(a, b) = НОД(b, a mod b), а НОД(a, 0) = a.
-- За два шага остаток уменьшается хотя бы вдвое, поэтому шагов O(log min(a, b)),
-- для чисел до 10^18 — не больше сотни. Тип Integer: Int на 32-битной системе не вмещает 10^18.
main :: IO ()
main = do
  [a, b] <- fmap (map read . words) getLine
  print (euclid a b)

euclid :: Integer -> Integer -> Integer
euclid a 0 = a
euclid a b = euclid b (a `mod` b)
