// Разбираем случаи от общего к частному, всё в целых числах.
// 1. Ломаная самопересекающаяся, если пересекаются стороны AB и CD или стороны BC и DA.
// 2. Без самопересечений четырёхугольник выпуклый, если и только если пересекаются диагонали AC и BD.
// 3. У выпуклого считаем пары параллельных противоположных сторон: 0 — выпуклый, 1 — трапеция,
//    2 — параллелограмм. У него противоположные стороны равны, а соседние углы дают в сумме 180°,
//    поэтому квадрат, ромб и прямоугольник различаем по |AB| = |BC| и прямому углу B.
// Параллельность — косое произведение 0, перпендикулярность — скалярное 0, длины — в квадратах.
// Числа до 80 000 по модулю: 16-битного целого мало, 32-битного Integer хватает. Время O(1).
program classify;

{$APPTYPE CONSOLE}

type
  TPoint = record
    x, y: Integer;
  end;

// Вектор из точки p в точку q.
function vec(p, q: TPoint): TPoint;
begin
  Result.x := q.x - p.x;
  Result.y := q.y - p.y;
end;

// Косое произведение: 0 — векторы параллельны, знак — в какую сторону поворот от u к v.
function cross(u, v: TPoint): Integer;
begin
  Result := u.x * v.y - u.y * v.x;
end;

// Скалярное произведение: 0 — векторы перпендикулярны; dot(u, u) — квадрат длины.
function dot(u, v: TPoint): Integer;
begin
  Result := u.x * v.x + u.y * v.y;
end;

// Точка r слева от прямой pq (на самой прямой её нет: никакие три точки не на одной прямой).
function left(p, q, r: TPoint): Boolean;
begin
  Result := cross(vec(p, q), vec(p, r)) > 0;
end;

// Отрезки pq и rs пересекаются: r и s по разные стороны от прямой pq, а p и q — от прямой rs.
function meet(p, q, r, s: TPoint): Boolean;
begin
  Result := (left(p, q, r) <> left(p, q, s)) and (left(r, s, p) <> left(r, s, q));
end;

var
  a, b, c, d, ab, bc, cd, da: TPoint;
  par: Integer;
  eq, rt: Boolean;

begin
  Read(a.x, a.y, b.x, b.y, c.x, c.y, d.x, d.y);
  ab := vec(a, b);
  bc := vec(b, c);
  cd := vec(c, d);
  da := vec(d, a);
  par := Ord(cross(ab, cd) = 0) + Ord(cross(bc, da) = 0);
  eq := dot(ab, ab) = dot(bc, bc);
  rt := dot(ab, bc) = 0;
  if meet(a, b, c, d) or meet(b, c, d, a) then
    Writeln('self-intersecting polyline')
  else if not meet(a, c, b, d) then
    Writeln('non-convex polygon')
  else if par = 0 then
    Writeln('convex polygon')
  else if par = 1 then
    Writeln('trapezoid')
  else if eq and rt then
    Writeln('square')
  else if eq then
    Writeln('rhombus')
  else if rt then
    Writeln('rectangle')
  else
    Writeln('parallelogram');
end.
