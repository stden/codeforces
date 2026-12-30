import java.util.Scanner;

// Long.toHexString(n) даёт запись n в шестнадцатеричной системе без ведущих нулей
// (для 0 — "0") строчными буквами a-f, toUpperCase() делает их заглавными.
// Без встроенной функции: делим n на 16, остатки 0..15 (цифры 0-9 и буквы A-F) —
// цифры справа налево. Время O(K * log N), K — количество чисел; читаем до конца ввода.
public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        StringBuilder ans = new StringBuilder();
        while (sc.hasNext())
            ans.append(Long.toHexString(Long.parseLong(sc.next())).toUpperCase()).append('\n');
        System.out.print(ans);
    }
}
