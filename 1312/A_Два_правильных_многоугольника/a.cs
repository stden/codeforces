using System;
using System.Text;

class Program {
    static void Main() {
        string[] nums = Console.In.ReadToEnd().Split(new char[0], StringSplitOptions.RemoveEmptyEntries);
        int t = int.Parse(nums[0]);
        var ans = new StringBuilder();
        for (int i = 0; i < t; i++) {
            int n = int.Parse(nums[1 + 2 * i]);
            int m = int.Parse(nums[2 + 2 * i]);
            // Вершины m-угольника — каждая (n / m)-я вершина n-угольника, значит, n должно делиться на m.
            ans.AppendLine(n % m == 0 ? "YES" : "NO");
        }
        Console.Write(ans);
    }
}
