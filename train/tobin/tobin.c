#include <stdio.h>

// Идея: делим n на 2, остатки от деления — двоичные цифры справа налево; для n = 0 ответ "0".
// В тестах есть n = 2^63 (больше 10^18 из условия), оно не помещается в long long,
// поэтому unsigned long long. Время O(T * log N).
int main(void) {
    int t, i;
    unsigned long long n;
    char s[65];
    scanf("%d", &t);
    while (t--) {
        scanf("%llu", &n);
        i = 64;
        s[i] = '\0';
        do {
            s[--i] = (char)('0' + n % 2);
            n /= 2;
        } while (n > 0);
        puts(s + i);
    }
    return 0;
}
