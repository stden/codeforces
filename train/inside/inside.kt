// Смотрим на многоугольник из вершины p0: диагонали p0 p[i] режут его на треугольники-«веер».
// Если точка q вне угла при p0 (правее луча p0→p1 или левее луча p0→p[n-1]) — она снаружи.
// Если внутри угла, бинпоиском по знаку векторного произведения находим угол веера
// между p[lo] и p[hi] = p[lo+1], куда попала q, и сравниваем q со стороной p[lo]p[hi]:
// снаружи, на стороне или внутри. Точка внутри треугольника, но на крайнем луче p0→p1
// или p0→p[n-1], лежит на границе. Обход заранее делаем против часовой стрелки.
// Всё в целых числах: координаты до 10^7, произведения до 8·10^14 — нужен 64-битный тип.
// Время O(N + K log N).
fun main() {
    val v = System.`in`.bufferedReader().readText().split(Regex("\\s+")).filter { it.isNotEmpty() }.map { it.toLong() }
    val n = v[0].toInt()
    val x0 = v[1]
    val y0 = v[2]
    val x = LongArray(n) { v[1 + 2 * it] - x0 } // координаты вершин относительно p0
    val y = LongArray(n) { v[2 + 2 * it] - y0 }
    if (x[1] * y[2] - y[1] * x[2] < 0) { // обход по часовой стрелке: разворачиваем, p0 остаётся первой
        x.reverse(1, n)
        y.reverse(1, n)
    }
    val k = v[2 * n + 1].toInt()
    val ans = StringBuilder()
    for (t in 0 until k) {
        val a = v[2 * n + 2 + 2 * t] - x0 // q относительно p0
        val b = v[2 * n + 3 + 2 * t] - y0
        val c1 = x[1] * b - y[1] * a // > 0: q левее луча p0→p1
        val c2 = x[n - 1] * b - y[n - 1] * a // < 0: q правее луча p0→p[n-1]
        if (c1 < 0 || c2 > 0) {
            ans.append("OUTSIDE\n")
            continue
        }
        var lo = 1
        var hi = n - 1
        while (hi - lo > 1) {
            val mid = (lo + hi) / 2
            if (x[mid] * b - y[mid] * a >= 0) lo = mid else hi = mid
        }
        val c = (x[hi] - x[lo]) * (b - y[lo]) - (y[hi] - y[lo]) * (a - x[lo])
        ans.append(if (c < 0) "OUTSIDE\n" else if (c == 0L || c1 == 0L || c2 == 0L) "BORDER\n" else "INSIDE\n")
    }
    print(ans)
}
