// Ход ставит одну из нулевых координат в единицу, то есть добавляет бит к номеру вершины.
// Значит, в вершину v можно прийти только из v без одного бита, а у такой вершины номер меньше.
// f[v] — лучшая сумма на пути из 0 в v; считаем вершины по возрастанию номера.
// Сложность O(2^N * N), память O(2^N).
fun main() {
    val nums = System.`in`.bufferedReader().readText().split(Regex("\\s+")).filter { it.isNotEmpty() }.map { it.toInt() }
    val n = nums[0]
    val m = 1 shl n
    val c = nums.subList(1, 1 + m)
    val f = IntArray(m)
    f[0] = c[0]
    for (v in 1 until m)
        f[v] = c[v] + (0 until n).filter { (v and (1 shl it)) != 0 }.maxOf { f[v xor (1 shl it)] }
    println(f[m - 1])
}
