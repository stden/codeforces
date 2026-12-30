// Идея: readLine читает строку целиком вместе с пробелами (без перевода строки),
// reverse берёт её символы от последнего к первому.
// Время O(n), память O(n), n — длина строки.
object Main {
  def main(args: Array[String]): Unit = {
    println(scala.io.StdIn.readLine().reverse)
  }
}
