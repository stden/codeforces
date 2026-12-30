// Жадно: пока n не ноль, берём из таблицы наибольшее значение, не большее n,
// дописываем его запись и вычитаем его из n. Кроме семи цифр в таблице есть
// пары с вычитанием (CM, CD, XC, XL, IX, IV), поэтому четырёх одинаковых
// цифр подряд и запрещённых сочетаний (VIV, VV, ...) не бывает.
// Сложность O(T * 14): запись числа до 3000 не длиннее 14 символов.
fun main() {
    val table = listOf(1000 to "M", 900 to "CM", 500 to "D", 400 to "CD", 100 to "C", 90 to "XC",
        50 to "L", 40 to "XL", 10 to "X", 9 to "IX", 5 to "V", 4 to "IV", 1 to "I")
    val nums = System.`in`.bufferedReader().readText().split(Regex("\\s+")).filter { it.isNotEmpty() }.map { it.toInt() }
    val ans = StringBuilder()
    for (k in 1..nums[0]) {
        var n = nums[k]
        for ((v, r) in table) {
            while (n >= v) {
                ans.append(r)
                n -= v
            }
        }
        ans.append('\n')
    }
    print(ans)
}
