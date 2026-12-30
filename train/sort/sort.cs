// Числа не больше 1000, поэтому сортируем подсчётом: cnt[v] — сколько раз
// встретилось число v, затем выписываем каждое v от 1 до 1000 ровно cnt[v] раз.
// Сложность O(n + 1000). Ввод и вывод — файлы sort.in и sort.out.
using System;
using System.Collections.Generic;
using System.IO;

class Program {
    static void Main() {
        string[] nums = File.ReadAllText("sort.in").Split(new char[0], StringSplitOptions.RemoveEmptyEntries);
        int n = int.Parse(nums[0]);
        int[] cnt = new int[1001];
        for (int i = 1; i <= n; i++)
            cnt[int.Parse(nums[i])]++;
        var ans = new List<string>();
        for (int v = 1; v <= 1000; v++)
            for (int k = 0; k < cnt[v]; k++)
                ans.Add(v.ToString());
        File.WriteAllText("sort.out", string.Join(" ", ans) + "\n");
    }
}
