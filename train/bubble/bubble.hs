-- Сортируем встроенной сортировкой sort из Data.List: O(n log n). Пузырёк из условия делает до
-- n(n-1)/2 ≈ 1.25·10^7 сравнений при n = 5000: тоже успел бы, но sort короче и быстрее.
import Data.List (sort)

main :: IO ()
main = do
  s <- getContents
  let (n : xs) = map read (words s) :: [Int]
  putStrLn (unwords (map show (sort (take n xs))))
