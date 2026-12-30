import Data.List (intercalate)

-- Цепная дробь sqrt(N). r — целая часть sqrt(N); если r * r = N, дробь конечна: [r].
-- Для остальных N остаток пишем как (sqrt(N) + m) / d с целыми m, d; сначала m = 0, d = 1, a = r.
-- Шаг: m = d * a - m, d = (N - m * m) / d (без остатка), новый член a = (r + m) / d (целая часть).
-- Период кончается первым членом, равным 2 * r. O(длины периода): при N <= 1000 до 60 шагов.
main :: IO ()
main = do
  n <- readLn :: IO Int
  let r = last (takeWhile (\x -> x * x <= n) [0 ..])
      per m d a
        | a == 2 * r = []
        | otherwise = a1 : per m1 d1 a1
        where
          m1 = d * a - m
          d1 = (n - m1 * m1) `div` d
          a1 = (r + m1) `div` d1
  putStrLn $
    if r * r == n
      then "[" ++ show r ++ "]"
      else "[" ++ show r ++ ";(" ++ intercalate "," (map show (per 0 1 r)) ++ ")]"
