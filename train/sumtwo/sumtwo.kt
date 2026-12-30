// Идея: два указателя. i идёт с начала, j с конца массива (он отсортирован).
// Если a[i] + a[j] < x, то a[i] мало даже с самым большим из оставшихся — сдвигаем i.
// Если a[i] + a[j] > x, то a[j] велико даже с самым маленьким — сдвигаем j.
// Индексы могут совпадать (x = a[i] + a[i]), поэтому цикл идёт, пока i <= j.
// Время O(n), память O(n). Сумма доходит до 2·10^9 — у самой границы Int, поэтому Long.
fun main() {
    val s = System.`in`.bufferedReader().readText().split(Regex("\\s+")).filter { it.isNotEmpty() }
    val n = s[0].toInt()
    val x = s[1].toLong()
    val a = LongArray(n) { s[2 + it].toLong() }
    var i = 0
    var j = n - 1
    while (i <= j && a[i] + a[j] != x) {
        if (a[i] + a[j] < x) i++ else j--
    }
    println(if (i <= j) "YES" else "NO")
}
