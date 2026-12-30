// Числа не больше 1000, поэтому сортируем подсчётом: cnt[v] — сколько раз
// встретилось число v, затем выписываем каждое v от 1 до 1000 ровно cnt[v] раз.
// Сложность O(n + 1000). Ввод и вывод — файлы sort.in и sort.out.
#include <fstream>
using namespace std;

int cnt[1001];

int main() {
    ifstream in("sort.in");
    ofstream out("sort.out");
    int n, v;
    in >> n;
    for (int i = 0; i < n; i++) {
        in >> v;
        cnt[v]++;
    }
    for (v = 1; v <= 1000; v++)
        for (int k = 0; k < cnt[v]; k++) {
            n--; // осталось вывести n чисел; после последнего — перевод строки
            out << v << (n > 0 ? ' ' : '\n');
        }
    return 0;
}
