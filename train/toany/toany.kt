// Делим n на b: остаток — младшая цифра (10..35 пишем буквами A..Z), частное переводим дальше.
// Цикл с проверкой в конце при n = 0 выполнится один раз и даст "0". n до 10^18 — Long.
// Пары «n b» читаем до конца ввода. Время O(K * log N), K — количество строк.
const val DIG = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

fun main() {
    val t = System.`in`.bufferedReader().readText().split(Regex("\\s+")).filter { it.isNotEmpty() }
    val ans = t.chunked(2).map { (x, y) ->
        var n = x.toLong()
        val b = y.toLong()
        var s = ""
        do {
            s = DIG[(n % b).toInt()] + s
            n /= b
        } while (n > 0)
        s
    }
    println(ans.joinToString("\n"))
}
