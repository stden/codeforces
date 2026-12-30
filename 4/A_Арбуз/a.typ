// Лист A4: краткое условие и подробный разбор задачи Codeforces 4A «Арбуз».
// Код берётся из a.py и brute.py этого каталога: после правки решения лист обновляется сам.

#set document(title: "Codeforces 4A — Арбуз")
#set page(
  paper: "a4",
  margin: (x: 1.8cm, y: 1.6cm),
  numbering: "1 / 1",
  header: align(right, text(size: 8pt, fill: luma(45%), [Codeforces 4A · Арбуз])),
)
#set text(font: "Libertinus Serif", size: 10.5pt, lang: "ru")
#set par(justify: true, leading: 0.6em)
#set figure(supplement: [Рис.])
// Все рисунки делят один счётчик: вид задан явно, иначе схема получала собственный номер.
#let fig(body, caption: none) = figure(body, caption: caption, kind: "fig")
#set table(stroke: 0.5pt + luma(60%), inset: 5pt)
#show figure.caption: set text(size: 9pt)
#show heading.where(level: 1): it => block(above: 0pt, below: 8pt, text(size: 17pt, weight: "bold", it.body))
#show heading.where(level: 2): it => block(above: 10pt, below: 5pt, text(size: 12.5pt, weight: "bold", it.body))
#show raw.where(block: true): it => block(
  width: 100%, fill: luma(96%), inset: 7pt, radius: 3pt, text(size: 8.5pt, it),
)

// Цвета: зелёный — чётный кусок и ответ YES, красный — нечётный кусок и ответ NO.
#let c-even = rgb("#43a047")
#let c-even-soft = rgb("#c8e6c9")
#let c-odd = rgb("#e53935")
#let c-odd-soft = rgb("#ffcdd2")
#let c-none = luma(93%)
#let cell = 16pt

// Клетка — один килограмм.
#let unit(fill) = rect(width: cell, height: cell, fill: fill, stroke: 0.5pt + luma(55%))

// Кусок из n килограммов с подписью под ним.
#let piece(n, fill, label) = box(
  width: calc.max(n * cell, 40pt),
  align(center, stack(
    dir: ttb,
    spacing: 3pt,
    align(center, stack(dir: ltr, spacing: 0pt, ..range(n).map(i => unit(fill)))),
    align(center, text(size: 9pt, label)),
  )),
)

// Разрез между кусками: пунктирная красная черта высотой в одну клетку.
#let cut = box(
  width: 12pt,
  height: cell,
  place(center + horizon, line(length: cell, angle: 90deg, stroke: (paint: c-odd, thickness: 1pt, dash: "dashed"))),
)

// Арбуз: кожура, мякоть и семечки.
#let watermelon(d) = box(width: d, height: d)[
  #place(center + horizon, circle(radius: d / 2, fill: rgb("#1b5e20")))
  #place(center + horizon, circle(radius: d / 2 - 5pt, fill: rgb("#dcedc8")))
  #place(center + horizon, circle(radius: d / 2 - 10pt, fill: rgb("#e53935")))
  #for (dx, dy) in ((-16pt, -10pt), (8pt, -18pt), (18pt, 8pt), (-8pt, 14pt), (2pt, -2pt), (-20pt, 4pt)) {
    place(center + horizon, dx: dx, dy: dy, circle(radius: 1.8pt, fill: black))
  }
]

// Узел схемы и стрелки.
#let node(body, fill: white) = box(
  fill: fill, stroke: 0.8pt + luma(30%), radius: 4pt, inset: (x: 6pt, y: 5pt),
  text(size: 10pt, body),
)
#let arw(body) = align(horizon + center, text(size: 9pt, body))
#let arwd(body) = align(center, stack(dir: ttb, text(size: 9pt, body), text(size: 11pt)[↓]))

// Страница 1: краткое условие.

#grid(
  columns: (auto, 1fr),
  column-gutter: 16pt,
  align: horizon,
  watermelon(3.4cm),
  [
    #text(size: 22pt, weight: "bold")[4A. Арбуз] \
    Codeforces, задача 4A · ограничение по времени: 1 секунда · по памяти: 64 МБ
  ],
)

== Краткое условие

Петя и Вася купили арбуз весом $w$ килограммов. Они хотят разделить его на две части так, чтобы вес каждой части был чётным числом килограммов. Части могут весить по-разному, но каждая должна быть положительной. Нужно определить, возможно ли такое деление.

*Входные данные.* В единственной строке записано целое число $w$ ($1 <= w <= 100$).

*Выходные данные.* Выведите `YES`, если арбуз можно разделить на две части, каждая из которых весит чётное число килограммов, и `NO` в противном случае.

== Пример

#table(
  columns: (1fr, 1fr),
  align: center,
  [*Входные данные*], [*Выходные данные*],
  [`8`], [`YES`],
)

Пояснение: $8 = 2 + 6$ (подходит и $4 + 4$).

#fig(
  stack(dir: ltr, spacing: 0pt,
    piece(2, c-even, [2 кг]),
    cut,
    piece(6, c-even, [6 кг]),
  ),
  caption: [Пример: арбуз 8 кг разрезан на части 2 и 6 кг. Обе части чётные.],
)

#block(width: 100%, fill: c-even-soft, inset: 9pt, radius: 3pt)[
  *Ответ.* `YES` тогда и только тогда, когда $w$ чётно и $w > 2$. Иначе ответ `NO`.
]

#pagebreak()

// Страницы 2–3: подробный разбор.

= Подробный разбор

#block(width: 100%, fill: c-even-soft, inset: 9pt, radius: 3pt)[
  *Идея в одной фразе.* Сумма двух чётных положительных частей всегда чётна и не меньше $2 + 2 = 4$. Поэтому ответ `YES` ровно тогда, когда $w$ чётно и $w >= 4$.
]

== 1. Переформулировка

Нужно найти такие целые положительные чётные числа $a$ и $b$, что $a + b = w$. Если такая пара существует, ответ `YES`, иначе `NO`.

== 2. Наблюдение первое: чётность

Сумма двух чётных чисел чётна. Значит, при нечётном $w$ равенство $a + b = w$ невозможно, и ответ `NO`.

Наглядно: чётная часть состоит из целых пар килограммов, а сумма пар снова делится на пары. Если остаётся один лишний килограмм, его не на что разбить.

#fig(
  stack(dir: ltr, spacing: 4pt,
    piece(2, c-even-soft, [пара]),
    piece(2, c-even-soft, [пара]),
    piece(2, c-even-soft, [пара]),
    piece(1, c-odd-soft, [1 кг]),
  ),
  caption: [$w = 7$: три пары килограммов и один одинокий килограмм.],
)

== 3. Наблюдение второе: положительность

Наименьшее положительное чётное число равно 2. Значит, каждая часть весит не меньше 2 кг, и $w = a + b >= 4$. Поэтому при $w = 2$ ответ `NO`. Разрезать 2 кг можно только так:
- $1 + 1$: обе части нечётные;
- $2 + 0$: нулевая часть не допускается.

#fig(
  stack(dir: ltr, spacing: 0pt,
    piece(1, c-odd-soft, [1 кг]),
    cut,
    piece(1, c-odd-soft, [1 кг]),
  ),
  caption: [$w = 2$: единственный допустимый разрез $1 + 1$ даёт две нечётные части.],
)

== 4. Построение для чётного $w >= 4$

Пусть $w$ чётно и $w >= 4$. Возьмём $a = 2$ и $b = w - 2$:
- $a = 2$ чётно и положительно;
- $b = w - 2$ чётно (чётное минус чётное) и $b >= 2 > 0$.

Значит, разбиение существует, и ответ `YES`.

#fig(
  stack(dir: ltr, spacing: 0pt,
    piece(2, c-even, [$a = 2$]),
    cut,
    piece(8, c-even, [$b = w - 2$]),
  ),
  caption: [Пример $w = 10$: части $2$ и $8$. Так же для любого чётного $w >= 4$.],
)

== 5. Итог и схема решения

#fig(
  grid(
    columns: 7,
    align: horizon + center,
    column-gutter: 5pt,
    row-gutter: 6pt,
    node[Вход: $w$], arw[→], node[$w$ чётно?], arw[да →], node[$w > 2$?], arw[да →], node(fill: c-even-soft)[`YES`],
    [], [], arwd[нет], [], arwd[нет], [], [],
    [], [], node(fill: c-odd-soft)[`NO`], [], node(fill: c-odd-soft)[`NO`], [], [],
  ),
  caption: [Схема решения: сначала чётность, затем положительность.],
)

#block(breakable: false)[#table(
  columns: (auto, auto, 1fr),
  inset: 3pt,
  align: (center, center, left),
  [*$w$*], [*Ответ*], [*Почему*],
  [1], [`NO`], [нечётно],
  [2], [`NO`], [единственный разрез $1 + 1$: обе части нечётные],
  [3], [`NO`], [нечётно],
  [4], [`YES`], [$2 + 2$],
  [5], [`NO`], [нечётно],
  [6], [`YES`], [$2 + 4$],
  [7], [`NO`], [нечётно],
  [8], [`YES`], [$2 + 6$],
  [9], [`NO`], [нечётно],
  [10], [`YES`], [$2 + 8$],
)]

#fig(
  grid(
    columns: 10,
    gutter: 3pt,
    ..range(1, 101).map(w => box(
      width: 36pt, height: 16pt,
      fill: if calc.even(w) and w > 2 { c-even-soft } else { c-none },
      align(center + horizon, text(size: 7.5pt, str(w))),
    )),
  ),
  caption: [Ответы для всех $w$ от 1 до 100. Зелёные клетки — `YES` (их 49: чётные от 4 до 100), серые — `NO`.],
)

== 6. Типичные ошибки

#block(width: 100%, fill: c-odd-soft, inset: 9pt, radius: 3pt, stroke: 0.8pt + c-odd)[
  - Ответ `YES` для всех чётных $w$. Так решение падает на $w = 2$.
  - Требование равных частей. Задача его не ставит: $8 = 2 + 6$ подходит так же, как $4 + 4$.
  - Нулевая часть. Каждая часть должна быть положительной.
  - Регистр ответа. Нужно `YES` и `NO` заглавными буквами, без кавычек.
]

== 7. Решение

Программа из файла `a.py`:

#raw(read("a.py").trim(), lang: "python", block: true)

Сложность: $O(1)$ по времени и по памяти.

== 8. Альтернатива: перебор

Можно не выводить формулу и перебрать все $a$ от $1$ до $w - 1$, проверяя, что $a$ и $w - a$ чётны. При $w <= 100$ это не больше $100$ проверок. Эта программа — эталон `brute.py`: стресс-тест в `check.py` сравнивает с ней решение на случайных входах.

#raw(read("brute.py").trim(), lang: "python", block: true)

== Что запомнить

- Сумма двух чётных чисел чётна: отсюда проверка чётности $w$.
- Условие «каждая часть положительна» отрезает $w = 2$. Граничные значения проверяйте отдельно.
- Формулу полезно сверить с перебором на малых значениях.
