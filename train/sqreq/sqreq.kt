import java.util.Locale
import kotlin.math.roundToLong
import kotlin.math.sqrt

// Идея: у a, b, c не больше 3 знаков после точки, поэтому после умножения на 1000
// (с округлением до ближайшего: в double 4096.289 * 1000 = 4096288.99999...)
// они становятся целыми, а корни не меняются. Тогда D = b^2 - 4ac — точное целое
// до 5*10^14 (Long), и случаи D < 0, D = 0, D > 0 различаются без погрешности.
// Случаи: a = b = 0 — x любое (c = 0) или корней нет; a = 0 — один корень -c/b;
// иначе по знаку D: 0, 1 или 2 корня (-b ± sqrt(D)) / 2a в порядке возрастания.
// Время O(1), память O(1).
fun main() {
    val (a, b, c) = System.`in`.bufferedReader().readText().split(Regex("\\s+")).filter { it.isNotEmpty() }
        .map { (it.toDouble() * 1000).roundToLong() }
    val d = b * b - 4 * a * c
    val ans = when {
        a == 0L && b == 0L -> if (c == 0L) "-1" else "0"
        a == 0L -> String.format(Locale.US, "1 %.10f", -c.toDouble() / b)
        d < 0L -> "0"
        d == 0L -> String.format(Locale.US, "1 %.10f", -b.toDouble() / (2 * a))
        else -> {
            val x1 = (-b - sqrt(d.toDouble())) / (2 * a)
            val x2 = (-b + sqrt(d.toDouble())) / (2 * a)
            String.format(Locale.US, "2 %.10f %.10f", minOf(x1, x2), maxOf(x1, x2))
        }
    }
    println(ans)
}
