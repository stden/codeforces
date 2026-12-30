import Data.Char (toUpper)
import Numeric (showHex)

-- showHex n "" даёт запись n в шестнадцатеричной системе без ведущих нулей
-- (для 0 — "0") строчными буквами a-f, map toUpper делает их заглавными.
-- Без встроенной функции: делим n на 16, остатки 0..15 (цифры 0-9 и буквы A-F) —
-- цифры справа налево. Время O(K * log N), K — количество чисел; читаем до конца ввода.
main :: IO ()
main = do
  s <- getContents
  putStr (unlines [map toUpper (showHex (read w :: Integer) "") | w <- words s])
