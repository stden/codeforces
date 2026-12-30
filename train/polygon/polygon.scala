// Многоугольник простой, поэтому он выпуклый, если во всех вершинах он поворачивает
// в одну сторону. Поворот в вершине b между рёбрами a->b и b->c — знак векторного
// произведения (b - a) x (c - b): плюс — налево, минус — направо, ноль — три точки
// на одной прямой, такой поворот пропускаем. Вершины обходим по кругу. Ответ NO,
// если встретились повороты в обе стороны. Время O(n), память O(n).
import java.io.PrintWriter

object Main {
  def main(args: Array[String]): Unit = {
    val src = scala.io.Source.fromFile("polygon.in")
    val nums = src.mkString.split("\\s+").filter(_.nonEmpty).map(_.toLong)
    src.close()
    val n = nums(0).toInt
    val x = Array.tabulate(n)(i => nums(1 + 2 * i))
    val y = Array.tabulate(n)(i => nums(2 + 2 * i))
    // Векторное произведение рёбер i->j и j->k: поворот в вершине j.
    val cr = Array.tabulate(n) { i =>
      val (j, k) = ((i + 1) % n, (i + 2) % n)
      (x(j) - x(i)) * (y(k) - y(j)) - (y(j) - y(i)) * (x(k) - x(j))
    }
    val out = new PrintWriter("polygon.out")
    out.println(if (cr.exists(_ > 0) && cr.exists(_ < 0)) "NO" else "YES")
    out.close()
  }
}
