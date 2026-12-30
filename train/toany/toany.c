// Делим n на b: остаток — младшая цифра (10..35 пишем буквами A..Z), частное переводим дальше.
// Цифры пишем с конца буфера; цикл с проверкой в конце при n = 0 даёт "0". n до 10^18 — long long.
// Пары «n b» читаем до конца ввода. Время O(K * log N), K — количество строк.
#include <stdio.h>

int main(void) {
    const char *DIG = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ";
    char s[70];
    long long n, b;
    while (scanf("%lld %lld", &n, &b) == 2) {
        int k = 69;
        s[k] = '\0';
        do {
            s[--k] = DIG[n % b];
            n /= b;
        } while (n > 0);
        printf("%s\n", s + k);
    }
    return 0;
}
