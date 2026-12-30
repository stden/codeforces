{-# OPTIONS_GHC -O2 #-}
-- Прагма включает оптимизацию: на tsweb ghc запускается без -O, и тогда решето работает больше 2 с.
-- Решето Эратосфена: s ! k = True, пока число k не вычеркнуто как составное; 0 и 1 не простые.
-- Для каждого простого i, i * i <= N, вычёркиваем кратные i, начиная с i * i:
-- меньшие кратные уже вычеркнуты меньшими простыми. Невычеркнутые числа — простые.
-- Изменяемый неупакованный массив STUArray: решето на списках слишком медленное.
-- Время O(N log log N), память O(N).
import Control.Monad
import Data.Array.ST
import Data.Array.Unboxed

sieve :: Int -> UArray Int Bool
sieve n = runSTUArray $ do
  s <- newArray (0, n) True
  writeArray s 0 False
  writeArray s 1 False
  forM_ (takeWhile (\i -> i * i <= n) [2 ..]) $ \i -> do
    p <- readArray s i
    when p $ forM_ [i * i, i * i + i .. n] $ \j -> writeArray s j False
  return s

main :: IO ()
main = do
  n <- readLn
  let s = sieve n
  putStrLn (unwords [show k | k <- [2 .. n], s ! k])
