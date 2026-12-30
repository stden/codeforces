// Числа не больше 1000, поэтому сортируем подсчётом: cnt[v] — сколько раз
// встретилось число v, затем выписываем каждое v от 1 до 1000 ровно cnt[v] раз.
// Сложность O(n + 1000). Ввод и вывод — файлы sort.in и sort.out.
import std.stdio, std.file, std.conv, std.algorithm, std.array;

void main() {
    auto nums = readText("sort.in").split.map!(to!int).array;
    int n = nums[0];
    auto cnt = new int[1001];
    foreach (i; 1 .. n + 1)
        cnt[nums[i]]++;
    string[] ans;
    foreach (v; 1 .. 1001)
        foreach (k; 0 .. cnt[v])
            ans ~= v.to!string;
    File("sort.out", "w").writeln(ans.join(" "));
}
