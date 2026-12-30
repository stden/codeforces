// Идея: рекурсивный перебор. Слагаемые пишем по невозрастанию, поэтому каждое
// разложение получается ровно один раз. Очередное слагаемое пробуем от большего
// к меньшему: так строки сразу идут от «N = N» до «N = 1 + ... + 1».
// Время и память O(p(N) * N), где p(30) = 5604 разложения; глубина рекурсии не больше N.
object Main {
  def main(args: Array[String]): Unit = {
    val n = scala.io.StdIn.readLine().trim.toInt
    val ans = new StringBuilder
    // s — сколько осталось набрать, m — наибольшее разрешённое слагаемое.
    def gen(s: Int, m: Int, parts: List[Int]): Unit =
      if (s == 0) ans.append(s"$n = ${parts.mkString(" + ")}\n")
      else for (x <- math.min(s, m) to 1 by -1) gen(s - x, x, parts :+ x)
    gen(n, n, Nil)
    print(ans)
  }
}
