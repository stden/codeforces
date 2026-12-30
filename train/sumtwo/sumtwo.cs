// Идея: два указателя. i идёт с начала, j с конца массива (он отсортирован).
// Если a[i] + a[j] < x, то a[i] мало даже с самым большим из оставшихся — сдвигаем i.
// Если a[i] + a[j] > x, то a[j] велико даже с самым маленьким — сдвигаем j.
// Индексы могут совпадать (x = a[i] + a[i]), поэтому цикл идёт, пока i <= j.
// Время O(n), память O(n). Сумма доходит до 2·10^9 — у самой границы int, поэтому long.
using System;

class Program {
    static void Main() {
        string[] s = Console.In.ReadToEnd().Split(new char[0], StringSplitOptions.RemoveEmptyEntries);
        int n = int.Parse(s[0]);
        long x = long.Parse(s[1]);
        long[] a = new long[n];
        for (int k = 0; k < n; k++)
            a[k] = long.Parse(s[2 + k]);
        int i = 0, j = n - 1;
        while (i <= j && a[i] + a[j] != x) {
            if (a[i] + a[j] < x)
                i++;
            else
                j--;
        }
        Console.WriteLine(i <= j ? "YES" : "NO");
    }
}
