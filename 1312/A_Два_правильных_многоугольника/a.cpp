#include <iostream>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        int n, m;
        cin >> n >> m;
        // Вершины m-угольника — каждая (n / m)-я вершина n-угольника, значит, n должно делиться на m.
        cout << (n % m == 0 ? "YES" : "NO") << '\n';
    }
    return 0;
}
