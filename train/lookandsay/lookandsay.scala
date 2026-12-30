object Main {
  def main(args: Array[String]): Unit = {
    val tok = scala.io.Source.stdin.mkString.split("\\s+").filter(_.nonEmpty)
    var s = tok(0)
    val n = tok(1).toInt
    // Следующий член — «прочтение» предыдущего: идём по группам одинаковых цифр подряд
    // и для каждой группы пишем её длину, затем саму цифру.
    // Длина члена растёт примерно в 1.3 раза за шаг, 30-й член — до 5162 цифр.
    // Сложность O(суммарной длины всех членов).
    println(s)
    for (_ <- 2 to n) {
      val t = new StringBuilder
      var i = 0
      while (i < s.length) {
        var j = i
        while (j < s.length && s(j) == s(i)) j += 1
        t.append(j - i).append(s(i)) // группа s[i..j-1]: длина и цифра
        i = j
      }
      s = t.toString
      println(s)
    }
  }
}
