import java.util.Locale

// Идея: у a, b, c не больше 3 знаков после точки, поэтому после умножения на 1000
// (с округлением до ближайшего: в double 4096.289 * 1000 = 4096288.99999...)
// они становятся целыми, а корни не меняются. Тогда D = b^2 - 4ac — точное целое
// до 5*10^14 (Long), и случаи D < 0, D = 0, D > 0 различаются без погрешности.
// Случаи: a = b = 0 — x любое (c = 0) или корней нет; a = 0 — один корень -c/b;
// иначе по знаку D: 0, 1 или 2 корня (-b ± sqrt(D)) / 2a в порядке возрастания.
// Время O(1), память O(1).
object Main {
  def main(args: Array[String]): Unit = {
    val Array(a, b, c) = scala.io.Source.stdin.mkString.split("\\s+").filter(_.nonEmpty).map(s => math.round(s.toDouble * 1000))
    val d = b * b - 4 * a * c
    val ans =
      if (a == 0 && b == 0) (if (c == 0) "-1" else "0")
      else if (a == 0) "1 %.10f".formatLocal(Locale.US, -c.toDouble / b)
      else if (d < 0) "0"
      else if (d == 0) "1 %.10f".formatLocal(Locale.US, -b.toDouble / (2 * a))
      else {
        val x1 = (-b - math.sqrt(d.toDouble)) / (2 * a)
        val x2 = (-b + math.sqrt(d.toDouble)) / (2 * a)
        "2 %.10f %.10f".formatLocal(Locale.US, x1 min x2, x1 max x2)
      }
    println(ans)
  }
}
