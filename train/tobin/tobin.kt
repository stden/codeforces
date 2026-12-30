// Идея: toBigInteger().toString(2) даёт запись числа в двоичной системе без ведущих нулей, для 0 — "0".
// В тестах есть число 2^63 (больше 10^18 из условия), оно не помещается в Long, поэтому BigInteger.
// Время O(T * log N).
fun main() {
    val nums = System.`in`.bufferedReader().readText().split(Regex("\\s+")).filter { it.isNotEmpty() }
    val t = nums[0].toInt()
    println((1..t).joinToString("\n") { nums[it].toBigInteger().toString(2) })
}
