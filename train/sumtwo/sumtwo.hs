-- Идея: два указателя. i идёт с начала, j с конца массива (он отсортирован).
-- Если a[i] + a[j] < x, то a[i] мало даже с самым большим из оставшихся — сдвигаем i.
-- Если a[i] + a[j] > x, то a[j] велико даже с самым маленьким — сдвигаем j.
-- Индексы могут совпадать (x = a[i] + a[i]), поэтому идём, пока i <= j.
-- Время O(n), память O(n). Сумма до 2·10^9 помещается даже в 32-битный Int.
-- Ввод до 1 МБ, поэтому ByteString и readInt; массив UArray даёт доступ a ! i за O(1).
import qualified Data.ByteString.Char8 as B
import Data.Array.Unboxed
import Data.Maybe (fromJust)

main :: IO ()
main = do
  inp <- B.getContents
  let (n : x : xs) = map (fst . fromJust . B.readInt) (B.words inp)
      a = listArray (0, n - 1) xs :: UArray Int Int
      go i j
        | i > j = "NO"
        | a ! i + a ! j == x = "YES"
        | a ! i + a ! j < x = go (i + 1) j
        | otherwise = go i (j - 1)
  putStrLn (go 0 (n - 1))
