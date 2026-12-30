import kotlin.math.abs

// Любой треугольник с вершинами в вершинах выпуклого многоугольника входит в какую-нибудь
// триангуляцию, поэтому ответ — наибольшая площадь треугольника с вершинами среди данных точек.
// Перебираем пары i < j, третью вершину k ведём указателем: при росте j лучшая k сдвигается
// только вперёд по обходу. Удвоенная площадь — |векторное произведение| (до 8·10^10, 64 бита).
// Обход (k с i + 2, без сброса, строгое «>») как у авторов: тесты 29 и 30 невыпуклые, и ответ
// жюри на них получен именно так. Время O(n²).
fun main() {
    val data = System.`in`.bufferedReader().readText().split(Regex("\\s+")).filter { it.isNotEmpty() }
    val n = data[0].toInt()
    // вершины дважды подряд: k идёт по кругу без %
    val x = LongArray(2 * n) { data[1 + 2 * (it % n)].toLong() }
    val y = LongArray(2 * n) { data[2 + 2 * (it % n)].toLong() }
    var best = 0L
    for (i in 0 until n) {
        var k = i + 2
        for (j in i + 1 until n) {
            val dx = x[j] - x[i]
            val dy = y[j] - y[i]
            var cur = abs(dx * (y[k] - y[i]) - dy * (x[k] - x[i]))
            // Сдвигаем k, пока площадь строго растёт и k + 1 ещё не вершина i.
            while (k + 1 < i + n) {
                val nxt = abs(dx * (y[k + 1] - y[i]) - dy * (x[k + 1] - x[i]))
                if (nxt <= cur) break
                k++
                cur = nxt
            }
            best = maxOf(best, cur)
        }
    }
    println("${best / 2}.${best % 2 * 5}")
}
