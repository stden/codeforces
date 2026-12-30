// Сортируем встроенной сортировкой sorted: O(n log n). Пузырёк из условия делает до
// n(n-1)/2 ≈ 1.25·10^7 сравнений при n = 5000: тоже успел бы, но sorted короче и быстрее.
// Числа до 10^9 помещаются в 32-битный Int.
object Main {
  def main(args: Array[String]): Unit = {
    val nums = scala.io.Source.stdin.mkString.split("\\s+").filter(_.nonEmpty).map(_.toInt)
    val n = nums(0)
    println(nums.slice(1, 1 + n).sorted.mkString(" "))
  }
}
