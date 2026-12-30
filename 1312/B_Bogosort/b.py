import sys

t = int(input())
ans = []
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    # При i < j после сортировки по убыванию a_i >= a_j, поэтому
    # (j - a_j) - (i - a_i) = (j - i) + (a_i - a_j) > 0.
    ans.append(" ".join(map(str, sorted(a, reverse=True))))
sys.stdout.write("\n".join(ans) + "\n")
