// Идея: кладём числа последовательности в хеш-множество HashSet. Проверка «есть ли x
// в множестве» занимает в среднем O(1), а просмотр всей последовательности — O(n):
// n * k = 1.5 * 10^9 сравнений, долго. Время O(n + k), память O(n + k).
using System;
using System.Collections.Generic;
using System.Text;

class Program {
    static void Main() {
        string[] nums = Console.In.ReadToEnd().Split(new char[0], StringSplitOptions.RemoveEmptyEntries);
        int n = int.Parse(nums[0]);
        var s = new HashSet<int>();
        for (int i = 2; i < 2 + n; i++)
            s.Add(int.Parse(nums[i]));
        var ans = new StringBuilder();
        for (int i = 2 + n; i < nums.Length; i++)
            ans.AppendLine(s.Contains(int.Parse(nums[i])) ? "YES" : "NO");
        Console.Write(ans);
    }
}
