-- Многоугольник простой, поэтому он выпуклый, если во всех вершинах он поворачивает
-- в одну сторону. Поворот в вершине b между рёбрами a->b и b->c — знак векторного
-- произведения (b - a) x (c - b): плюс — налево, минус — направо, ноль — три точки
-- на одной прямой, такой поворот пропускаем. Вершины обходим по кругу. Ответ NO,
-- если встретились повороты в обе стороны. Время O(n), память O(n).
import qualified Data.ByteString.Char8 as B

main :: IO ()
main = do
  s <- B.readFile "polygon.in"
  let (n : xs) = map (maybe 0 fst . B.readInteger) (B.words s)
      p = take (fromInteger n) (toPairs xs)
      -- Вершины, сдвинутые по кругу на k: следующая и через одну.
      rot k = drop k p ++ take k p
      -- Векторное произведение рёбер a->b и b->c: поворот в вершине b.
      cr = [(bx - ax) * (cy - by) - (by - ay) * (cx - bx) | ((ax, ay), (bx, by), (cx, cy)) <- zip3 p (rot 1) (rot 2)]
  writeFile "polygon.out" (if any (> 0) cr && any (< 0) cr then "NO\n" else "YES\n")
  where
    toPairs (a : b : r) = (a, b) : toPairs r
    toPairs _ = []
