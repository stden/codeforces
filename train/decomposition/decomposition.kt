// Идея: рекурсивный перебор. Слагаемые пишем по невозрастанию, поэтому каждое
// разложение получается ровно один раз. Очередное слагаемое пробуем от большего
// к меньшему: так строки сразу идут от «N = N» до «N = 1 + ... + 1».
// Время и память O(p(N) * N), где p(30) = 5604 разложения; глубина рекурсии не больше N.
fun main() {
    val n = readLine()!!.trim().toInt()
    val ans = StringBuilder()
    // s — сколько осталось набрать, m — наибольшее разрешённое слагаемое.
    fun gen(s: Int, m: Int, parts: List<Int>) {
        if (s == 0) ans.append("$n = ${parts.joinToString(" + ")}\n")
        else for (x in minOf(s, m) downTo 1) gen(s - x, x, parts + x)
    }
    gen(n, n, listOf())
    print(ans)
}
