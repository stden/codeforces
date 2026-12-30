// Решето Эратосфена: s[k] = true, пока число k не вычеркнуто как составное; 0 и 1 не простые.
// Для каждого простого i, i * i <= N, вычёркиваем кратные i, начиная с i * i:
// меньшие кратные уже вычеркнуты меньшими простыми. Невычеркнутые числа — простые.
// Время O(N log log N), память O(N).
fun main() {
    val n = readLine()!!.trim().toInt()
    val s = BooleanArray(n + 1) { it >= 2 }
    var i = 2
    while (i * i <= n) {
        if (s[i]) for (j in i * i..n step i) s[j] = false
        i++
    }
    println((2..n).filter { s[it] }.joinToString(" "))
}
