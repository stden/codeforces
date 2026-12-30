import Text.Printf (printf)

-- Идея: у a, b, c не больше 3 знаков после точки, поэтому после умножения на 1000
-- (с округлением до ближайшего: в double 4096.289 * 1000 = 4096288.99999...)
-- они становятся целыми, а корни не меняются. Тогда D = b^2 - 4ac — точное целое
-- (Integer), и случаи D < 0, D = 0, D > 0 различаются без погрешности.
-- Случаи: a = b = 0 — x любое (c = 0) или корней нет; a = 0 — один корень -c/b;
-- иначе по знаку D: 0, 1 или 2 корня (-b ± sqrt(D)) / 2a в порядке возрастания.
-- Время O(1), память O(1).
solve :: Integer -> Integer -> Integer -> String
solve a b c
  | a == 0 && b == 0 = if c == 0 then "-1" else "0"
  | a == 0 = "1 " ++ fmt (toD (-c) / toD b)
  | d < 0 = "0"
  | d == 0 = "1 " ++ fmt (toD (-b) / toD (2 * a))
  | otherwise = "2 " ++ fmt (min x1 x2) ++ " " ++ fmt (max x1 x2)
  where
    d = b * b - 4 * a * c
    toD = fromIntegral :: Integer -> Double
    fmt = printf "%.10f" :: Double -> String
    x1 = (toD (-b) - sqrt (toD d)) / toD (2 * a)
    x2 = (toD (-b) + sqrt (toD d)) / toD (2 * a)

main :: IO ()
main = do
  s <- getContents
  let [a, b, c] = [round (read t * 1000 :: Double) | t <- words s]
  putStrLn (solve a b c)
