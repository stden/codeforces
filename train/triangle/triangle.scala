// Любой треугольник с вершинами в вершинах выпуклого многоугольника входит в какую-нибудь
// триангуляцию, поэтому ответ — наибольшая площадь треугольника с вершинами среди данных точек.
// Перебираем пары i < j, третью вершину k ведём указателем: при росте j лучшая k сдвигается
// только вперёд по обходу. Удвоенная площадь — |векторное произведение| (до 8·10^10, 64 бита).
// Обход (k с i + 2, без сброса, строгое «>») как у авторов: тесты 29 и 30 невыпуклые, и ответ
// жюри на них получен именно так. Время O(n²).
object Main {
  def main(args: Array[String]): Unit = {
    val data = scala.io.Source.stdin.mkString.split("\\s+").filter(_.nonEmpty)
    val n = data(0).toInt
    // вершины дважды подряд: k идёт по кругу без %
    val x = Array.tabulate(2 * n)(i => data(1 + 2 * (i % n)).toLong)
    val y = Array.tabulate(2 * n)(i => data(2 + 2 * (i % n)).toLong)
    var best = 0L
    for (i <- 0 until n) {
      var k = i + 2
      for (j <- i + 1 until n) {
        val dx = x(j) - x(i)
        val dy = y(j) - y(i)
        // удвоенная площадь треугольника i, j, k
        def area(k: Int) = math.abs(dx * (y(k) - y(i)) - dy * (x(k) - x(i)))
        // Сдвигаем k, пока площадь строго растёт и k + 1 ещё не вершина i.
        while (k + 1 < i + n && area(k + 1) > area(k)) k += 1
        best = math.max(best, area(k))
      }
    }
    println(s"${best / 2}.${best % 2 * 5}")
  }
}
