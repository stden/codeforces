// Будет съедено k = min(N, M) конфет, и порядок важен: первую конфету можно выбрать N способами,
// вторую N - 1, ..., k-ю N - k + 1. Ответ — произведение N * (N - 1) * ... * (N - k + 1).
// При N = M = 100 это 100! (158 цифр), поэтому нужны длинные числа (BigInt). Время O(k) умножений.
object Main {
  def main(args: Array[String]): Unit = {
    val Array(n, m) = scala.io.Source.stdin.mkString.trim.split("\\s+").map(_.toInt)
    var ans = BigInt(1)
    for (i <- 0 until n.min(m)) ans *= n - i
    println(ans)
  }
}
