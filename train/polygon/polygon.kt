// Многоугольник простой, поэтому он выпуклый, если во всех вершинах он поворачивает
// в одну сторону. Поворот в вершине b между рёбрами a->b и b->c — знак векторного
// произведения (b - a) x (c - b): плюс — налево, минус — направо, ноль — три точки
// на одной прямой, такой поворот пропускаем. Вершины обходим по кругу. Ответ NO,
// если встретились повороты в обе стороны. Время O(n), память O(n).
import java.io.File

fun main() {
    val nums = File("polygon.in").readText().split(Regex("\\s+")).filter { it.isNotEmpty() }.map { it.toLong() }
    val n = nums[0].toInt()
    val x = LongArray(n) { nums[1 + 2 * it] }
    val y = LongArray(n) { nums[2 + 2 * it] }
    var left = false
    var right = false
    for (i in 0 until n) {
        val j = (i + 1) % n
        val k = (i + 2) % n
        // Векторное произведение рёбер i->j и j->k: поворот в вершине j.
        val cr = (x[j] - x[i]) * (y[k] - y[j]) - (y[j] - y[i]) * (x[k] - x[j])
        if (cr > 0) left = true
        if (cr < 0) right = true
    }
    File("polygon.out").writeText(if (left && right) "NO\n" else "YES\n")
}
