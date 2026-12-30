-- Идея: кладём числа последовательности в множество Data.IntSet. Проверка «есть ли x
-- в множестве» идёт по битам числа, не больше 64 шагов, а просмотр всей
-- последовательности — O(n): n * k = 1.5 * 10^9 сравнений, долго.
-- Время O(n + k), память O(n + k). Ввод большой, поэтому ByteString и readInt.
import qualified Data.ByteString.Char8 as B
import qualified Data.IntSet as S
import Data.Maybe (fromJust)

main :: IO ()
main = do
  inp <- B.getContents
  let (n : _ : xs) = map (fst . fromJust . B.readInt) (B.words inp)
      s = S.fromList (take n xs)
  B.putStr (B.unlines [B.pack (if S.member x s then "YES" else "NO") | x <- drop n xs])
