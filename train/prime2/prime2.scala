// Пробуем делители d = 2, 3, ... пока d * d <= p: если у p есть делитель, кроме 1 и p,
// то найдётся и делитель не больше sqrt(p). Цикл остановился с d * d > p — делителей нет.
// Единица не простая. Ввод и вывод через файлы prime2.in и prime2.out, как в условии.
// Время O(sqrt(p)): не больше 31 622 шагов при p <= 10^9; память O(1).
// d не больше 31 623, поэтому d * d <= 1 000 014 129 < 2^31 и помещается в Int.
import java.io.PrintWriter

object Main {
  def main(args: Array[String]): Unit = {
    val src = scala.io.Source.fromFile("prime2.in")
    val p = src.mkString.trim.toInt
    src.close()
    var d = 2
    while (d * d <= p && p % d != 0) d += 1
    val out = new PrintWriter("prime2.out")
    out.println(if (p > 1 && d * d > p) "YES" else "NO")
    out.close()
  }
}
