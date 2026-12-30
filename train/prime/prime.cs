// Решето Эратосфена: s[k] = true, пока число k не вычеркнуто как составное; 0 и 1 не простые.
// Для каждого простого i, i * i <= N, вычёркиваем кратные i, начиная с i * i:
// меньшие кратные уже вычеркнуты меньшими простыми. Невычеркнутые числа — простые.
// Время O(N log log N), память O(N).
using System;
using System.Collections.Generic;

class Program {
    static void Main() {
        int n = int.Parse(Console.ReadLine());
        var s = new bool[n + 1];
        for (int k = 2; k <= n; k++)
            s[k] = true;
        for (int i = 2; i * i <= n; i++)
            if (s[i])
                for (int j = i * i; j <= n; j += i)
                    s[j] = false;
        var ans = new List<int>();
        for (int k = 2; k <= n; k++)
            if (s[k])
                ans.Add(k);
        Console.WriteLine(string.Join(" ", ans));
    }
}
