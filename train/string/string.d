// Идея: readln читает строку целиком вместе с пробелами, chomp отрезает только перевод
// строки ("\n" или "\r\n"; strip отрезал бы и пробелы в конце, а в ответе они ведущие),
// retro берёт символы от последнего к первому. Время O(n), память O(n), n — длина строки.
import std.stdio, std.string, std.range;

void main() {
    auto s = readln.chomp; // auto, а не string: в файле string.d имя модуля string закрывает тип
    writeln(s.retro);
}
