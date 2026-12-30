-- Идея: зелёный зубец k-й шестерёнки касается оси в моменты t, где t `mod` a_k == b_k.
-- Перебираем только моменты касания первой шестерёнки: b_1, b_1 + a_1, b_1 + 2 a_1, ...
-- Первый момент, подходящий всем шестерёнкам, и есть ответ. Ответ меньше
-- НОК(a) <= 50 * 49 * 47 * 43 = 4 951 450, поэтому хватает Int.
-- Шагов не больше НОК(a) / a_1 <= 115 150. Время O(N * НОК(a) / a_1), память O(N).
main :: IO ()
main = do
  s <- getContents
  let (n : xs) = map read (words s) :: [Int]
      (a, b) = splitAt n (take (2 * n) xs)
      fits t = and (zipWith (\x y -> t `mod` x == y) a b)
  print (head (filter fits [head b, head b + head a ..]))
