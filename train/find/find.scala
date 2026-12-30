// Идея: кладём числа последовательности в хеш-множество Set. Проверка «есть ли x
// в множестве» занимает в среднем O(1), а просмотр всей последовательности — O(n):
// n * k = 1.5 * 10^9 сравнений, долго. Время O(n + k), память O(n + k).
object Main {
  def main(args: Array[String]): Unit = {
    val nums = scala.io.Source.stdin.mkString.split("\\s+").filter(_.nonEmpty).map(_.toInt)
    val n = nums(0)
    val s = nums.slice(2, 2 + n).toSet
    println(nums.drop(2 + n).map(x => if (s(x)) "YES" else "NO").mkString("\n"))
  }
}
