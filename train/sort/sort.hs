-- Числа не больше 1000, поэтому сортируем подсчётом: cnt ! v — сколько раз
-- встретилось число v, затем выписываем каждое v от 1 до 1000 ровно cnt ! v раз.
-- Сложность O(n + 1000). Ввод и вывод — файлы sort.in и sort.out.
-- Ввод большой, поэтому ByteString и readInt; UArray считает строго, без цепочек отложенных сумм.
import qualified Data.ByteString.Char8 as B
import Data.Array.Unboxed

main :: IO ()
main = do
  s <- B.readFile "sort.in"
  let (n : xs) = map (maybe 0 fst . B.readInt) (B.words s)
      cnt = accumArray (+) 0 (1, 1000) [(x, 1) | x <- take n xs] :: UArray Int Int
  writeFile "sort.out" (unwords [show v | (v, c) <- assocs cnt, _ <- [1 .. c]] ++ "\n")
