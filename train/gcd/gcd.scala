// Алгоритм Евклида: НОД(a, b) = НОД(b, a mod b), а НОД(a, 0) = a.
// За два шага остаток уменьшается хотя бы вдвое, поэтому шагов O(log min(a, b)),
// для чисел до 10^18 — не больше сотни. Такие числа не помещаются в Int, поэтому Long.
object Main {
  def main(args: Array[String]): Unit = {
    var Array(a, b) = scala.io.StdIn.readLine().trim.split("\\s+").map(_.toLong)
    while (b > 0) {
      val r = a % b
      a = b
      b = r
    }
    println(a)
  }
}
