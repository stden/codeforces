// n.toString(16) даёт запись n в шестнадцатеричной системе без ведущих нулей
// (для 0 — "0") строчными буквами a-f, uppercase() делает их заглавными.
// Без встроенной функции: делим n на 16, остатки 0..15 (цифры 0-9 и буквы A-F) —
// цифры справа налево. Время O(K * log N), K — количество чисел; читаем до конца ввода.
fun main() {
    val nums = System.`in`.bufferedReader().readText().split(Regex("\\s+")).filter { it.isNotEmpty() }
    println(nums.joinToString("\n") { it.toLong().toString(16).uppercase() })
}
