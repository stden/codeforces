using System;
using System.Text;

// n.ToString("X") даёт запись n в шестнадцатеричной системе заглавными буквами A-F
// без ведущих нулей, для 0 — "0". Без встроенной функции: делим n на 16,
// остатки 0..15 (цифры 0-9 и буквы A-F) — цифры справа налево.
// Время O(K * log N), K — количество чисел; читаем числа до конца ввода.
class Program {
    static void Main() {
        string[] nums = Console.In.ReadToEnd().Split(new char[0], StringSplitOptions.RemoveEmptyEntries);
        var ans = new StringBuilder();
        foreach (string s in nums)
            ans.AppendLine(long.Parse(s).ToString("X"));
        Console.Write(ans);
    }
}
