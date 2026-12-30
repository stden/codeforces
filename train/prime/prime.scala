// Решето Эратосфена: s(k) = true, пока число k не вычеркнуто как составное; 0 и 1 не простые.
// Для каждого простого i, i * i <= N, вычёркиваем кратные i, начиная с i * i:
// меньшие кратные уже вычеркнуты меньшими простыми. Невычеркнутые числа — простые.
// Время O(N log log N), память O(N).
object Main {
  def main(args: Array[String]): Unit = {
    val n = scala.io.StdIn.readLine().trim.toInt
    val s = Array.tabulate(n + 1)(_ >= 2)
    var i = 2
    while (i * i <= n) {
      if (s(i)) for (j <- i * i to n by i) s(j) = false
      i += 1
    }
    println((2 to n).filter(s(_)).mkString(" "))
  }
}
