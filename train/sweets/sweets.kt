// Будет съедено k = min(N, M) конфет, и порядок важен: первую конфету можно выбрать N способами,
// вторую N - 1, ..., k-ю N - k + 1. Ответ — произведение N * (N - 1) * ... * (N - k + 1).
// При N = M = 100 это 100! (158 цифр), поэтому нужны длинные числа (BigInteger). Время O(k) умножений.
import java.math.BigInteger

fun main() {
    val (n, m) = System.`in`.bufferedReader().readText().trim().split(Regex("\\s+")).map { it.toInt() }
    var ans = BigInteger.ONE
    for (i in 0 until minOf(n, m)) ans *= (n - i).toBigInteger()
    println(ans)
}
