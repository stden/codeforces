// Сортируем встроенной сортировкой sorted(): O(n log n). Пузырёк из условия делает до
// n(n-1)/2 ≈ 1.25·10^7 сравнений при n = 5000: тоже успел бы, но sorted() короче и быстрее.
// Числа до 10^9 помещаются в 32-битный Int.
fun main() {
    val nums = System.`in`.bufferedReader().readText().split(Regex("\\s+")).filter { it.isNotEmpty() }.map { it.toInt() }
    val n = nums[0]
    println(nums.subList(1, 1 + n).sorted().joinToString(" "))
}
