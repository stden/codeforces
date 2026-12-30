import std.stdio, std.conv, std.algorithm, std.array;

void main() {
    string all;
    foreach (line; stdin.byLine) all ~= line.idup ~ " ";
    auto nums = all.split.map!(to!int).array;
    int t = nums[0];
    string[] ans;
    foreach (i; 0 .. t) {
        int n = nums[1 + 2 * i], m = nums[2 + 2 * i];
        // Вершины m-угольника — каждая (n / m)-я вершина n-угольника, значит, n должно делиться на m.
        ans ~= n % m == 0 ? "YES" : "NO";
    }
    writeln(ans.join("\n"));
}
