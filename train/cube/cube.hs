-- Ход ставит одну из нулевых координат в единицу, то есть добавляет бит к номеру вершины.
-- Значит, в вершину v можно прийти только из v без одного бита, а у такой вершины номер меньше.
-- f ! v — лучшая сумма на пути из 0 в v; считаем вершины по возрастанию номера.
-- Сложность O(2^N * N), память O(2^N).
-- Массив f ленивый: его элементы можно задавать через другие элементы того же f.
import Data.Array
import Data.Bits

main :: IO ()
main = do
  s <- getContents
  let (n : xs) = map read (words s) :: [Int]
      m = shiftL 1 n
      c = listArray (0, m - 1) xs :: Array Int Int
      f = listArray (0, m - 1) (map best [0 .. m - 1]) :: Array Int Int
      best 0 = c ! 0
      best v = c ! v + maximum [f ! xor v (bit j) | j <- [0 .. n - 1], testBit v j]
  print (f ! (m - 1))
