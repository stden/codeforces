// Решение команды «ИТМО 1» (enot110, izban, Belonogov), Codeforces, отправка 18062720:
// GNU C++11, «Полное решение», 124 мс — самое быстрое в статусе задачи.
// Изменения к оригиналу: cnt[11] для десятизначных чисел и long long pw для 10^10.
// Разбор — в sol.md, раздел «Решение ИТМО».
#include <iostream>
#include <cmath>
#include <vector>
#include <map>
#include <set>
#include <string>
#include <cstring>
#include <queue>
#include <ctime>
#include <cassert>
#include <cstdio>
#include <algorithm>
#include <unordered_set>
#include <unordered_map>
#include <bitset>

using namespace std;

#define fr first
#define sc second
#define mp make_pair
#define pb push_back
#define epr(...) fprintf(stderr, __VA_ARGS__)
#define db(x) cerr << #x << " = " << x << endl
#define db2(x, y) cerr << "(" << #x << ", " << #y << ") = (" << x << ", " << y << ")\n";
#define db3(x, y, z) cerr << "(" << #x << ", " << #y << ", " << #z << ") = (" << x << ", " << y << ", " << z << ")\n"
#define all(a) (a).begin(), (a).end()

#define equal equalll
#define less lesss
const int N = 1e5 + 10;
const long long INF = 1e9 + 19;

struct Seg {
	int type;
	int val;
	string s;
	int per;
	Seg():per(0) { }
	Seg(int type, int val): type(type), val(val) { }
	void Epr() {
		cerr << "type val s per: " << type << " " << val << " " << s << " " << per << endl;
	}
};

int n, k;
pair < int, int > a[N];
int cnt[11];
Seg b[N];

void read() {
	scanf("%d%d", &n, &k);
	for (int i = 0; i < n; i++) {
		scanf("%d", &a[i].fr);
	}
}

string toString(int x) {
	string tmp;
	for (; x > 0; x /= 10)
		tmp.pb('0' + x % 10);
	reverse(tmp.begin(), tmp.end());
	return tmp;
}

string getS(int x, int sumLen, int cur) {
	string tmp = toString(x);
	string res;
	for (int i = 0; i < sumLen; i++)
		res += tmp[i % cur];
	return res;
}

string solve() {
	memset(cnt, 0, sizeof cnt);
	for (int i = 0; i < n; i++)
		b[i].s.clear();
	for (int i = 0; i < n; i++) {
		int x = a[i].fr;
		int len = 0;
		for (; x > 0; x /= 10, len++);
		a[i].sc = len;
	}

	for (int i = 0; i < n; i++) {
		cnt[a[i].sc]++;
	}
	int cur = 0;
	for (; k >= 0; ) {
		if (cnt[cur] <= k) {
			k -= cnt[cur];
			cur++;
		}
		else
			break;
	}


	int h = 0;
	for (int i = 0; i < n; i++)
		if (a[i].sc >= cur) {
			a[h++] = a[i];
		}

	int g = cnt[cur] - k;

	assert(g > 0);


	n = h;
	for (int i = 0; i < n; i++) {
		if (a[i].sc == cur) {
			b[i] = Seg(1, a[i].fr);
		}
		else {
			int pref = a[i].fr;
			for (int j = 0; j < a[i].sc - cur; j++)
				pref /= 10;
			b[i] = Seg(2, pref);
			b[i].s = toString(a[i].fr);
		}
	}

	h = 0;
	for (int i = 0; i < n; i++) {
		if (b[i].type == 1) {
			b[h++] = b[i];
		}
		else {
			if (h > 0 && b[h - 1].type == 2) {
				b[h - 1].s += b[i].s;
			}
			else {
				b[h++] = b[i];
			}
		}
	}

	n = h;

	for (int i = 0; i < n; i++) {
		if (b[i].type == 2) {
			b[i].per = 0;
			for (int j = 0; j < (int)b[i].s.size(); j++) {
				if (b[i].s[j] != b[i].s[j % cur]) {
					if (b[i].s[j % cur] > b[i].s[j])
						b[i].per = -1;
					else
						b[i].per = 1;
					break;
				}
			}
		}
	}

	string answer;

	//db(cur);
	//db(k);
	//db(n);
	//for (int i = 0; i < n; i++)
		//b[i].Epr();

	long long pw = 1;
	for (int i = 0; i < cur; i++)
		pw *= 10;

	for (int i = 0; i < n; i++) {
		//cerr << endl;
		//db2(answer, i);
		if (b[i].type == 2) {
			answer += b[i].s;
		}
		else {
			int x = b[i].val;
			int cntX = 1;
			int sumLenX = 0;
			int lx = 0;
			bool flag = 0;
			//db(i);
			for (int j = i + 1; j < n; j++) {
				int action = -1;
				if (b[j].type == 1) {
					if (b[j].val == x) {
						cntX++;
					}
					if (b[j].val < x) {
						if (lx < k)
							lx++;
						else {
							action = 1;
						}
					}
					if (b[j].val > x) {
						action = 2;
					}
				}
				if (b[j].type == 2) {
					if (b[j].val < x) {
						action = 1;
					}
					if (b[j].val > x) {
						action = 2;
					}
					if (b[j].val == x) {
						if (b[j].per == 0) {
							sumLenX += b[j].s.size();
							int shift = b[j].s.size() % cur;
							long long xx = x;
							for (int t = 0; t < shift; t++) {
								xx *= 10;
								long long f = xx / pw;
								xx %= pw;
								xx += f;
							}
							x = xx;
							//db(x);
						}
						if (b[j].per < 0)
							action = 1;
						if (b[j].per > 0)
							action = 2;
					}
				}
				//db(action);

				if (action == 1) {
					//db("here");
					int pos = j - 1;
					for (; ; pos--) {
						if (b[pos].type == 1) {
							if (b[pos].val == x)
								break;
						}
						if (b[pos].type == 2)
							break;
						lx--;
					}
					int cntPrintX = min(g, cntX);
					sumLenX += cntPrintX * cur;
					//db(cntX);
					answer += getS(b[i].val, sumLenX, cur);
					i = pos;

					k -= lx + (cntX - cntPrintX);
					g -= cntPrintX;
					assert(k >= 0);
					flag = 1;
					break;
				}
				if (action == 2) {
					//db("here");
					int cntPrintX = max(0, cntX - (k - lx));
					sumLenX += cntPrintX * cur;
					answer += getS(b[i].val, sumLenX, cur);
					i = j - 1;
					flag = 1;
					k -= lx;
					g -= cntPrintX;
					k -= cntX - cntPrintX;
					assert(k >= 0);
					break;
				}
			}
			//db(flag);
			//db2(answer, i);
			//db(x);

			if (!flag) {
				//db2(answer, "LAST");
				cntX -= (k - lx);
				//db(answer);
				//db(x);
				//db2(k, lx);
				assert(cntX >= 0);
				sumLenX += cntX * cur;
				answer += getS(b[i].val, sumLenX, cur);
				i = n;
			}
		}
	}

	return answer;
}

string y[N];

string stupid() {
	string answer;
	for (int i = 0; i < n; i++)
		y[i] = toString(a[i].fr);
	for (int i = 0; i < n - k; i++)
		answer += y[i];
	for (int mask = 0; mask < (1 << n); mask++) {
		int cnt = __builtin_popcount(mask);
		if (cnt == k) {
			string tmp;
			for (int i = 0; i < n; i++)
				if (((mask >> i) & 1) == 0)
					tmp += y[i];
			if (tmp.size() > answer.size() || (tmp.size() == answer.size() && tmp > answer)) {
				answer = tmp;
			}
		}
	}

	return answer;
}

void printTest() {
	cout << n << " " << k << endl;
	for (int i = 0; i < n; i++)
		cout << a[i].fr << " ";
	cout << endl;

}

void stress() {
	for (int tt = 0; ; tt++) {
		db(tt);
		srand(tt);
		//n = rand() % 10 + 2;
		n = 10;
		k = rand() % (n - 1) + 1;
		for (int i = 0; i < n; i++) {
			int len = rand() % 4 + 1;
			int x = 0;
			for (int j = 0; j < len; j++)
				x = x * 10 + rand() % 3 + 1;
			a[i].fr = x;
		}
		printTest();
		auto r2 = stupid();
		auto r1 = solve();
		db2(r1, r2);
		//return;
		assert(r1 == r2);
	}

}


int main(){
#ifdef DEBUG
    freopen("in", "r", stdin);
    //freopen("out", "w", stdout);
#endif
    if (1) {
        int k = 1;
        for (int tt = 0; tt < k; tt++) {
            read();
            //cout << stupid() << endl;
            cout << solve() << endl;
        }
    }
    else {
        stress();
    }

    return 0;
}
