import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.next();
        int n = sc.nextInt();
        // Следующий член — «прочтение» предыдущего: идём по группам одинаковых цифр подряд
        // и для каждой группы пишем её длину, затем саму цифру.
        // Длина члена растёт примерно в 1.3 раза за шаг, 30-й член — до 5162 цифр.
        // Сложность O(суммарной длины всех членов).
        System.out.println(s);
        for (int k = 1; k < n; k++) {
            StringBuilder t = new StringBuilder();
            int i = 0;
            while (i < s.length()) {
                int j = i;
                while (j < s.length() && s.charAt(j) == s.charAt(i))
                    j++;
                t.append(j - i).append(s.charAt(i)); // группа s[i..j-1]: длина и цифра
                i = j;
            }
            s = t.toString();
            System.out.println(s);
        }
    }
}
