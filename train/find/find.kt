// Идея: кладём числа последовательности в хеш-множество HashSet. Проверка «есть ли x
// в множестве» занимает в среднем O(1), а просмотр всей последовательности — O(n):
// n * k = 1.5 * 10^9 сравнений, долго. Время O(n + k), память O(n + k).
fun main() {
    val nums = System.`in`.bufferedReader().readText().split(Regex("\\s+")).filter { it.isNotEmpty() }.map { it.toInt() }
    val n = nums[0]
    val s = nums.subList(2, 2 + n).toHashSet()
    println(nums.drop(2 + n).joinToString("\n") { if (it in s) "YES" else "NO" })
}
