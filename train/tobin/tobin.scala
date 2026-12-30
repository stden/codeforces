// Идея: BigInt(s).toString(2) даёт запись числа в двоичной системе без ведущих нулей, для 0 — "0".
// В тестах есть число 2^63 (больше 10^18 из условия), оно не помещается в Long, поэтому BigInt.
// Время O(T * log N).
object Main {
  def main(args: Array[String]): Unit = {
    val nums = scala.io.Source.stdin.mkString.split("\\s+").filter(_.nonEmpty)
    val t = nums(0).toInt
    println((1 to t).map(i => BigInt(nums(i)).toString(2)).mkString("\n"))
  }
}
