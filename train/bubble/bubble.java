// Сортируем встроенной сортировкой Arrays.sort: O(n log n). Пузырёк из условия делает до
// n(n-1)/2 ≈ 1.25·10^7 сравнений при n = 5000: тоже успел бы, но Arrays.sort короче и быстрее.
// Числа до 10^9 помещаются в 32-битный int.
import java.util.Arrays;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++)
            a[i] = sc.nextInt();
        Arrays.sort(a);
        StringBuilder ans = new StringBuilder();
        for (int i = 0; i < n; i++)
            ans.append(a[i]).append(i + 1 < n ? ' ' : '\n');
        System.out.print(ans);
    }
}
