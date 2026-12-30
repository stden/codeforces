// Числа не больше 1000, поэтому сортируем подсчётом: cnt[v] — сколько раз
// встретилось число v, затем выписываем каждое v от 1 до 1000 ровно cnt[v] раз.
// Сложность O(n + 1000). Ввод и вывод — файлы sort.in и sort.out.
import java.io.File

fun main() {
    val nums = File("sort.in").readText().split(Regex("\\s+")).filter { it.isNotEmpty() }.map { it.toInt() }
    val n = nums[0]
    val cnt = IntArray(1001)
    for (i in 1..n) cnt[nums[i]]++
    val ans = (1..1000).flatMap { v -> List(cnt[v]) { v } }
    File("sort.out").writeText(ans.joinToString(" ") + "\n")
}
