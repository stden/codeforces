main :: IO ()
main = do
  s <- getContents
  let (t : xs) = map read (words s) :: [Int]
      pairs = take t (toPairs xs)
  putStr (unlines [if n `mod` m == 0 then "YES" else "NO" | (n, m) <- pairs])
  where
    -- Вершины m-угольника — каждая (n / m)-я вершина n-угольника, значит, n должно делиться на m.
    toPairs (a : b : r) = (a, b) : toPairs r
    toPairs _ = []
