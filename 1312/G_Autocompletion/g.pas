program AutocompletionG;

// f[v] — минимум секунд, чтобы получить строку v.
// pm[v] — минимум по предкам u величины f[u] - C(u) + [u in S].
// child[v*26 + c] — потомок узла v по букве c (0, если его нет).

var
  n, k, i, j, v, p, c, cc, top, cnt, g, best, cand: int64;
  letter: integer;
  s1: string;
  par, f, pm, stk, a: array of int64;
  child: array of int64;
  inS: array of boolean;

begin
  read(n);
  setlength(par, n + 1);
  setlength(child, (n + 1) * 26);
  for i := 1 to n do
  begin
    read(p);
    read(s1);
    par[i] := p;
    // read(string) забирает остаток строки, включая пробел перед буквой: берём последний символ.
    letter := ord(s1[length(s1)]) - ord('a');
    child[p * 26 + letter] := i;
  end;

  read(k);
  setlength(a, k);
  for j := 0 to k - 1 do
    read(a[j]);

  setlength(inS, n + 1);
  for j := 0 to k - 1 do
    inS[a[j]] := true;

  setlength(f, n + 1);
  setlength(pm, n + 1);
  setlength(stk, n + 2);
  for i := 0 to n do
    pm[i] := 1000000000000000000;

  cnt := 0;
  top := 0;
  // Корень: g = 0, поэтому pm детей корня = 0. Кладём в стек в обратном порядке букв.
  for letter := 25 downto 0 do
  begin
    c := child[letter];
    if c > 0 then
    begin
      pm[c] := 0;
      top := top + 1;
      stk[top] := c;
    end;
  end;

  while top > 0 do
  begin
    v := stk[top];
    top := top - 1;
    p := par[v];
    if inS[v] then
    begin
      cnt := cnt + 1;
      cand := pm[v] + cnt;
      if f[p] + 1 < cand then
        f[v] := f[p] + 1
      else
        f[v] := cand;
      g := f[v] - cnt + 1;
    end
    else
    begin
      f[v] := f[p] + 1;
      g := f[v] - cnt;
    end;
    for letter := 25 downto 0 do
    begin
      cc := child[v * 26 + letter];
      if cc > 0 then
      begin
        best := pm[v];
        if g < best then
          best := g;
        pm[cc] := best;
        top := top + 1;
        stk[top] := cc;
      end;
    end;
  end;

  for j := 0 to k - 1 do
  begin
    write(f[a[j]]);
    if j < k - 1 then
      write(' ');
  end;
  writeln;
end.
