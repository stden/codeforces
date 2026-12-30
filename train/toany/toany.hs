-- Если n < b, это одна цифра (и n = 0 даёт "0"); иначе пишем n div b в системе b
-- и приписываем младшую цифру n mod b (10..35 — буквы A..Z).
-- Integer, чтобы 10^18 влезло и при 32-битном Int.
-- Пары «n b» читаем до конца ввода. Время O(K * log N), K — количество строк.
import qualified Data.ByteString.Char8 as B
import Data.Maybe (fromJust)

dig :: String
dig = ['0' .. '9'] ++ ['A' .. 'Z']

conv :: Integer -> Integer -> String
conv n b
  | n < b = [dig !! fromIntegral n]
  | otherwise = conv (n `div` b) b ++ [dig !! fromIntegral (n `mod` b)]

main :: IO ()
main = do
  s <- B.getContents
  let nums = map (fst . fromJust . B.readInteger) (B.words s)
  putStr (unlines [conv n b | (n, b) <- pairs nums])
  where
    pairs (a : b : r) = (a, b) : pairs r
    pairs _ = []
