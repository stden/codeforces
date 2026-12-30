// Идея: числа и их сумма доходят до 2^63 - 1. В Int (до 2^31 - 1) они не помещаются,
// а 64-битный знаковый Long вмещает ровно до 2^63 - 1, поэтому складываем в нём
// без переполнения. Время O(1), память O(1).
object Main {
  def main(args: Array[String]): Unit = {
    val Array(a, b) = scala.io.Source.stdin.mkString.trim.split("\\s+").map(_.toLong)
    println(a + b)
  }
}
