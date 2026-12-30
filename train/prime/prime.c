// Решето Эратосфена: s[k] = 1, пока число k не вычеркнуто как составное; 0 и 1 не простые.
// Для каждого простого i, i * i <= N, вычёркиваем кратные i, начиная с i * i:
// меньшие кратные уже вычеркнуты меньшими простыми. Невычеркнутые числа — простые.
// Время O(N log log N), память O(N): 10^7 байт.
#include <stdio.h>
#include <string.h>

#define MAXN 10000000

static char s[MAXN + 1];

int main(void) {
    int n, i, j, k;
    scanf("%d", &n);
    memset(s, 1, n + 1);
    s[0] = s[1] = 0;
    for (i = 2; i * i <= n; i++)
        if (s[i])
            for (j = i * i; j <= n; j += i)
                s[j] = 0;
    for (k = 2; k <= n; k++)
        if (s[k])
            printf(k == 2 ? "%d" : " %d", k);
    printf("\n");
    return 0;
}
