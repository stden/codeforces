// Пробуем делители d = 2, 3, ... пока d * d <= p: если у p есть делитель, кроме 1 и p,
// то найдётся и делитель не больше sqrt(p). Цикл остановился с d * d > p — делителей нет.
// Единица не простая. Ввод и вывод через файлы prime2.in и prime2.out, как в условии.
// Время O(sqrt(p)): не больше 31 622 шагов при p <= 10^9; память O(1).
// d не больше 31 623, поэтому d * d <= 1 000 014 129 < 2^31 и помещается в int.
import std.stdio, std.file, std.conv, std.string;

void main() {
    int p = readText("prime2.in").strip.to!int;
    int d = 2;
    while (d * d <= p && p % d != 0)
        d++;
    File("prime2.out", "w").writeln(p > 1 && d * d > p ? "YES" : "NO");
}
