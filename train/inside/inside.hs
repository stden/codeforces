{-# OPTIONS_GHC -O2 #-}
-- Прагма включает оптимизацию: на tsweb ghc запускается без -O.
import qualified Data.ByteString.Char8 as B
import Data.Array.Unboxed
import Data.Int (Int64)
import Data.Maybe (fromJust)

-- Смотрим на многоугольник из вершины p0: диагонали p0 p[i] режут его на треугольники-«веер».
-- Если точка q вне угла при p0 (правее луча p0→p1 или левее луча p0→p[n-1]) — она снаружи.
-- Если внутри угла, бинпоиском по знаку векторного произведения находим угол веера
-- между p[lo] и p[hi] = p[lo+1], куда попала q, и сравниваем q со стороной p[lo]p[hi]:
-- снаружи, на стороне или внутри. Точка внутри треугольника, но на крайнем луче p0→p1
-- или p0→p[n-1], лежит на границе. Обход заранее делаем против часовой стрелки.
-- Всё в целых числах: координаты до 10^7, произведения до 8·10^14 — нужен 64-битный тип.
-- Время O(N + K log N).
main :: IO ()
main = do
  s <- B.getContents
  let (n : rest) = map (fst . fromJust . B.readInt) (B.words s)
      (ps, k : qs) = splitAt (2 * n) rest
      ((x0, y0) : others) = pairs ps
      rel = [(px - x0, py - y0) | (px, py) <- others] -- вершины p1..p[n-1] относительно p0
      -- обход по часовой стрелке: разворачиваем, p0 остаётся первой
      p = (0, 0) : if cross (head rel) (rel !! 1) < 0 then reverse rel else rel
      x = listArray (0, n - 1) (map fst p) :: UArray Int Int64
      y = listArray (0, n - 1) (map snd p) :: UArray Int Int64
      solve (qx, qy)
        | c1 < 0 || c2 > 0 || c < 0 = "OUTSIDE"
        | c == 0 || c1 == 0 || c2 == 0 = "BORDER"
        | otherwise = "INSIDE"
        where
          a = qx - x0 -- q относительно p0
          b = qy - y0
          cr i = x ! i * b - y ! i * a -- > 0: q левее луча p0→p[i]
          c1 = cr 1
          c2 = cr (n - 1)
          search lo hi
            | hi - lo <= 1 = (lo, hi)
            | cr mid >= 0 = search mid hi
            | otherwise = search lo mid
            where mid = (lo + hi) `div` 2
          (lo, hi) = search 1 (n - 1)
          c = (x ! hi - x ! lo) * (b - y ! lo) - (y ! hi - y ! lo) * (a - x ! lo)
  putStr (unlines (map solve (take k (pairs qs))))
  where
    pairs (a : b : r) = (fromIntegral a, fromIntegral b) : pairs r
    pairs _ = []
    cross (ax, ay) (bx, by) = ax * by - ay * bx
