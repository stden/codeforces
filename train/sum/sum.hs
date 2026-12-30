-- Идея: числа и их сумма доходят до 2^63 - 1. Int на 32-битном GHC вмещает только
-- до 2^31 - 1, а Integer — целые без ограничения размера, поэтому складываем в Integer
-- без переполнения. Время O(1), память O(1).
main :: IO ()
main = do
  s <- getContents
  let [a, b] = map read (words s) :: [Integer]
  print (a + b)
