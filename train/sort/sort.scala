// Числа не больше 1000, поэтому сортируем подсчётом: cnt(v) — сколько раз
// встретилось число v, затем выписываем каждое v от 1 до 1000 ровно cnt(v) раз.
// Сложность O(n + 1000). Ввод и вывод — файлы sort.in и sort.out.
import java.io.PrintWriter

object Main {
  def main(args: Array[String]): Unit = {
    val src = scala.io.Source.fromFile("sort.in")
    val nums = src.mkString.split("\\s+").filter(_.nonEmpty).map(_.toInt)
    src.close()
    val n = nums(0)
    val cnt = new Array[Int](1001)
    for (i <- 1 to n) cnt(nums(i)) += 1
    val ans = (1 to 1000).flatMap(v => Seq.fill(cnt(v))(v))
    val out = new PrintWriter("sort.out")
    out.println(ans.mkString(" "))
    out.close()
  }
}
