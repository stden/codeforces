// n.toHexString даёт запись n в шестнадцатеричной системе без ведущих нулей
// (для 0 — "0") строчными буквами a-f, toUpperCase делает их заглавными.
// Без встроенной функции: делим n на 16, остатки 0..15 (цифры 0-9 и буквы A-F) —
// цифры справа налево. Время O(K * log N), K — количество чисел; читаем до конца ввода.
object Main {
  def main(args: Array[String]): Unit = {
    val nums = scala.io.Source.stdin.mkString.split("\\s+").filter(_.nonEmpty)
    println(nums.map(_.toLong.toHexString.toUpperCase).mkString("\n"))
  }
}
