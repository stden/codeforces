# Эталон: обход в ширину по всем строкам, которые получаются удалением одной из двух подряд
# одинаковых подстрок, и выбор самой короткой (при равной длине — меньшей). Для коротких строк.
s = input().strip()
seen, todo = {s}, [s]
for t in todo:
    for i in range(len(t)):
        for ln in range(1, (len(t) - i) // 2 + 1):
            if t[i:i + ln] == t[i + ln:i + 2 * ln]:
                u = t[:i + ln] + t[i + 2 * ln:]
                if u not in seen:
                    seen.add(u)
                    todo.append(u)
print(min(seen, key=lambda t: (len(t), t)))
