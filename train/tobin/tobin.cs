using System;
using System.Text;

// Идея: делим n на 2, остатки от деления — двоичные цифры справа налево; для n = 0 ответ "0".
// В тестах есть n = 2^63 (больше 10^18 из условия), оно не помещается в long, поэтому ulong.
// Время O(T * log N).
class Program {
    static void Main() {
        string[] nums = Console.In.ReadToEnd().Split(new char[0], StringSplitOptions.RemoveEmptyEntries);
        int t = int.Parse(nums[0]);
        var ans = new StringBuilder();
        for (int i = 1; i <= t; i++) {
            ulong n = ulong.Parse(nums[i]);
            string s = "";
            do {
                s = n % 2 + s;
                n /= 2;
            } while (n > 0);
            ans.AppendLine(s);
        }
        Console.Write(ans);
    }
}
