// Ход ставит одну из нулевых координат в единицу, то есть добавляет бит к номеру вершины.
// Значит, в вершину v можно прийти только из v без одного бита, а у такой вершины номер меньше.
// f(v) — лучшая сумма на пути из 0 в v; считаем вершины по возрастанию номера.
// Сложность O(2^N * N), память O(2^N).
object Main {
  def main(args: Array[String]): Unit = {
    val nums = scala.io.Source.stdin.mkString.split("\\s+").filter(_.nonEmpty).map(_.toInt)
    val n = nums(0)
    val m = 1 << n
    val c = nums.slice(1, 1 + m)
    val f = new Array[Int](m)
    f(0) = c(0)
    // В Scala & слабее, чем !=, поэтому (v & (1 << j)) берём в скобки.
    for (v <- 1 until m)
      f(v) = c(v) + (0 until n).filter(j => (v & (1 << j)) != 0).map(j => f(v ^ (1 << j))).max
    println(f(m - 1))
  }
}
