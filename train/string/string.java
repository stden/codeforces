// Решение: readLine читает строку целиком вместе с пробелами (без перевода строки),
// StringBuilder.reverse ставит её символы от последнего к первому.
// Время O(n), память O(n), n — длина строки.
import java.io.BufferedReader;
import java.io.InputStreamReader;

public class Main {
    public static void main(String[] args) throws Exception {
        String s = new BufferedReader(new InputStreamReader(System.in)).readLine();
        System.out.println(new StringBuilder(s).reverse());
    }
}
