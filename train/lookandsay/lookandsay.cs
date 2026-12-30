using System;
using System.Text;

class Program {
    static void Main() {
        string[] tok = Console.In.ReadToEnd().Split(new char[0], StringSplitOptions.RemoveEmptyEntries);
        string s = tok[0];
        int n = int.Parse(tok[1]);
        // Следующий член — «прочтение» предыдущего: идём по группам одинаковых цифр подряд
        // и для каждой группы пишем её длину, затем саму цифру.
        // Длина члена растёт примерно в 1.3 раза за шаг, 30-й член — до 5162 цифр.
        // Сложность O(суммарной длины всех членов).
        Console.WriteLine(s);
        for (int k = 1; k < n; k++) {
            var t = new StringBuilder();
            int i = 0;
            while (i < s.Length) {
                int j = i;
                while (j < s.Length && s[j] == s[i])
                    j++;
                t.Append(j - i).Append(s[i]); // группа s[i..j-1]: длина и цифра
                i = j;
            }
            s = t.ToString();
            Console.WriteLine(s);
        }
    }
}
