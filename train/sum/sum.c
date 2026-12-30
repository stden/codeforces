/* Идея: числа и их сумма доходят до 2^63 - 1. В int (до 2^31 - 1) они не помещаются,
   а 64-битный знаковый long long вмещает ровно до 2^63 - 1, поэтому складываем в нём
   без переполнения (в scanf и printf — формат %lld). Время O(1), память O(1). */
#include <stdio.h>

int main(void) {
    long long a, b;
    scanf("%lld %lld", &a, &b);
    printf("%lld\n", a + b);
    return 0;
}
