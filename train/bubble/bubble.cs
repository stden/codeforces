// Сортируем встроенной сортировкой Array.Sort: O(n log n). Пузырёк из условия делает до
// n(n-1)/2 ≈ 1.25·10^7 сравнений при n = 5000: тоже успел бы, но Array.Sort короче и быстрее.
// Числа до 10^9 помещаются в 32-битный int.
using System;

class Program {
    static void Main() {
        string[] nums = Console.In.ReadToEnd().Split(new char[0], StringSplitOptions.RemoveEmptyEntries);
        int n = int.Parse(nums[0]);
        int[] a = new int[n];
        for (int i = 0; i < n; i++)
            a[i] = int.Parse(nums[1 + i]);
        Array.Sort(a);
        Console.WriteLine(string.Join(" ", a));
    }
}
