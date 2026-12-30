// Жадно: пока n не ноль, берём из таблицы наибольшее значение, не большее n,
// дописываем его запись и вычитаем его из n. Кроме семи цифр в таблице есть
// пары с вычитанием (CM, CD, XC, XL, IX, IV), поэтому четырёх одинаковых
// цифр подряд и запрещённых сочетаний (VIV, VV, ...) не бывает.
// Сложность O(T * 14): запись числа до 3000 не длиннее 14 символов.
using System;
using System.Text;

class Program {
    static void Main() {
        int[] v = { 1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1 };
        string[] r = { "M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I" };
        string[] nums = Console.In.ReadToEnd().Split(new char[0], StringSplitOptions.RemoveEmptyEntries);
        int t = int.Parse(nums[0]);
        var ans = new StringBuilder();
        for (int k = 1; k <= t; k++) {
            int n = int.Parse(nums[k]);
            for (int i = 0; i < 13; i++)
                while (n >= v[i]) {
                    ans.Append(r[i]);
                    n -= v[i];
                }
            ans.AppendLine();
        }
        Console.Write(ans);
    }
}
