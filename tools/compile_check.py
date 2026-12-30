"""Проверка синтаксиса и компиляции решений.

Python проверяется всегда. Остальные языки проверяются только если их файлы
изменились относительно базового коммита (--base). Без --base, при нулевом базе
или при ошибке git проверяются все файлы.
"""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ZERO_SHA = "0" * 40


def git(*args):
    res = subprocess.run(
        ["git", "-c", "core.quotepath=off", "-C", str(ROOT), *args],
        capture_output=True, text=True,
    )
    return res


def all_files():
    res = git("ls-files", "-z")
    return [ROOT / p for p in res.stdout.split("\0") if p]


def changed_files(base):
    """Множество изменённых файлов или None, если нужно проверить всё."""
    if not base or base == ZERO_SHA:
        return None
    res = git("diff", "--name-only", "-z", base, "HEAD")
    if res.returncode != 0:
        print(f"git diff не сработал, проверяю все файлы: {res.stderr.strip()}")
        return None
    return {ROOT / p for p in res.stdout.split("\0") if p}


def check_python(path):
    compile(path.read_text(encoding="utf-8"), str(path), "exec")


def command_for(path, tmp):
    """Команда проверки для файла другого языка или None, если языка нет в списке."""
    ext = path.suffix
    if ext == ".cpp":
        return ["g++", "-std=c++17", "-fsyntax-only", str(path)]
    if ext == ".rs":
        return ["rustc", "--edition", "2021", "--emit=metadata", "-o", str(tmp / "out"), str(path)]
    if ext == ".java":
        # Публичный класс должен называться как файл, поэтому копируем файл под именем класса.
        text = path.read_text(encoding="utf-8")
        match = re.search(r"public\s+(?:final\s+)?class\s+(\w+)", text)
        name = match.group(1) if match else path.stem
        copy = tmp / f"{name}.java"
        copy.write_text(text, encoding="utf-8")
        return ["javac", "-d", str(tmp), str(copy)]
    if ext == ".js":
        return ["node", "--check", str(path)]
    if ext == ".pl":
        return ["perl", "-c", str(path)]
    if ext == ".php":
        return ["php", "-l", str(path)]
    if ext == ".rb":
        return ["ruby", "-c", str(path)]
    if ext == ".go":
        return ["gofmt", "-e", str(path)]
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--base", default="", help="базовый коммит для списка изменённых файлов")
    args = parser.parse_args()

    changed = changed_files(args.base)
    problems = []

    for path in all_files():
        if path.suffix != ".py":
            continue
        try:
            check_python(path)
        except SyntaxError as err:
            problems.append(f"{path.relative_to(ROOT)}: {err}")
    print(f"python: проверено {sum(1 for p in all_files() if p.suffix == '.py')} файлов")

    with tempfile.TemporaryDirectory() as tmp_name:
        tmp = Path(tmp_name)
        for path in all_files():
            if not path.exists() or path.suffix == ".py":
                continue
            if changed is not None and path not in changed:
                continue
            cmd = command_for(path, tmp)
            if cmd is None:
                continue
            rel = path.relative_to(ROOT)
            if shutil.which(cmd[0]) is None:
                print(f"SKIP {rel}: нет инструмента {cmd[0]}")
                continue
            res = subprocess.run(cmd, capture_output=True, text=True)
            if res.returncode != 0:
                problems.append(f"{rel}: {res.stderr.strip() or res.stdout.strip()}")
            else:
                print(f"OK {rel}")

    if problems:
        print("\nОШИБКИ:")
        for line in problems:
            print(line)
        return 1
    print("\nВсе проверки прошли")
    return 0


if __name__ == "__main__":
    sys.exit(main())
