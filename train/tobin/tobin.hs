import Data.Char (intToDigit)
import Numeric (showIntAtBase)

-- Идея: showIntAtBase 2 даёт запись числа в двоичной системе без ведущих нулей, для 0 — "0".
-- В тестах есть число 2^63 (больше 10^18 из условия), оно не помещается в Int, поэтому Integer.
-- Время O(T * log N).
main :: IO ()
main = do
  s <- getContents
  let (t : xs) = words s
  putStr (unlines [showIntAtBase 2 intToDigit (read x :: Integer) "" | x <- take (read t) xs])
