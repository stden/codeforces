import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int t = sc.nextInt();
        StringBuilder ans = new StringBuilder();
        for (int i = 0; i < t; i++) {
            int n = sc.nextInt();
            int m = sc.nextInt();
            // Вершины m-угольника — каждая (n / m)-я вершина n-угольника, значит, n должно делиться на m.
            ans.append(n % m == 0 ? "YES" : "NO").append('\n');
        }
        System.out.print(ans);
    }
}
