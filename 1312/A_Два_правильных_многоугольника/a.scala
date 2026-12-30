object Main {
  def main(args: Array[String]): Unit = {
    val nums = scala.io.Source.stdin.mkString.split("\\s+").filter(_.nonEmpty).map(_.toInt)
    val t = nums(0)
    // Вершины m-угольника — каждая (n / m)-я вершина n-угольника, значит, n должно делиться на m.
    val ans = (0 until t).map { i => if (nums(1 + 2 * i) % nums(2 + 2 * i) == 0) "YES" else "NO" }
    println(ans.mkString("\n"))
  }
}
