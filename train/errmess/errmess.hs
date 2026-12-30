-- Стек ожиданий: на дне END (строка должна кончиться), выше для каждой открытой "(" —
-- то, что она ждёт: "|" или ")". Символ "(" допустим всегда и кладёт "|". Кроме него
-- допустима только вершина стека: "|" меняет её на ")", а ")" и END снимают её;
-- другой символ — ошибка "expected ( or <вершина>". Конец строки — символ END
-- на позиции n + 1. Время O(n), память O(n).
main :: IO ()
main = getContents >>= putStrLn . message . concat . words

-- Символы строки и END с номерами от 1; st — стек ожиданий, вершина в голове списка.
message :: String -> String
message s = go ["END"] (zip [1 :: Int ..] (map (: []) s ++ ["END"]))
  where
    go st ((i, c) : rest)
      | c == "(" = go ("|" : st) rest
      | c /= head st = "at position " ++ show i ++ ": expected ( or " ++ head st ++ ", found " ++ c
      | c == "|" = go (")" : tail st) rest
      | otherwise = go (tail st) rest
    go _ [] = "correct, length = " ++ show (length s)
