// Если A*X + B*Y = 1, то и (X + B, Y - A) — решение, поэтому X достаточно искать
// среди 0, 1, ..., B - 1. Тогда Y = (1 - A*X) / B и |Y| <= A <= 100, так что
// ограничение |X|, |Y| <= 10 000 выполнено. Такое X есть ровно тогда, когда
// НОД(A, B) = 1, иначе остаётся ответ «0 0». Сложность O(B).
// При X >= 1 число 1 - A*X < 0, и остаток от деления на B бывает отрицательным.
// Это не мешает: остаток сравниваем только с нулём, а делим лишь нацело.
using System;

class Program {
    static void Main() {
        string[] s = Console.In.ReadToEnd().Split(new char[0], StringSplitOptions.RemoveEmptyEntries);
        int a = int.Parse(s[0]), b = int.Parse(s[1]), x = 0, y = 0;
        for (int i = 0; i < b; i++)
            if ((1 - a * i) % b == 0) {
                x = i;
                y = (1 - a * i) / b;
                break;
            }
        Console.WriteLine(x + " " + y);
    }
}
