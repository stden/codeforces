use std::io::{self, Read};

// Как в x.py: начальный владелец карты известен, если в префиксе её уже отдавали или выложили
// в квартете; остальные, скрытые, карты весь префикс лежат у начального владельца. Проход по
// действиям даёт запреты для скрытых карт и требования «у x есть скрытая карта набора s».
// Раздача есть, если скрытые карты можно разложить по слотам (по слоту на требование и свободные
// места игроков) — паросочетание Куном. Первое плохое действие ищем бинарным поиском.
// O((n + 32³) log n).
// Массивы выделяются сразу нужного размера: слотов не больше 32 (по одному на карту), буфер слотов
// общий для всех шагов бинарного поиска.
const HID: usize = 4; // начальный владелец карты неизвестен
const GONE: usize = 5; // карта выложена в квартете
const ANY: usize = 8; // слот для карты любого набора
const FREE: usize = 32; // слот пуст

type Act = (usize, Option<usize>, usize, bool); // (x, y, карта, yes); квартет: y = None, карта — первая в наборе

fn aug(
    d: usize,
    slots: &[(usize, usize)],
    ban: &[u32],
    seen: &mut [bool],
    mt: &mut [usize],
) -> bool {
    for j in 0..slots.len() {
        let (p, s) = slots[j];
        if !seen[j] && ban[d] >> p & 1 == 0 && (s == ANY || s == d / 4) {
            seen[j] = true;
            if mt[j] == FREE || aug(mt[j], slots, ban, seen, mt) {
                mt[j] = d;
                return true;
            }
        }
    }
    false
}

// Есть ли раздача, при которой действия acts не нарушают правил. need — буфер на 32 слота.
fn ok(acts: &[Act], need: &mut Vec<(usize, usize)>) -> bool {
    let mut own = [HID; 32];
    for &(x, y, c, yes) in acts {
        match y {
            None => {
                for d in c..c + 4 {
                    if own[d] == HID {
                        own[d] = x;
                    }
                }
            }
            Some(y) => {
                if yes && own[c] == HID {
                    own[c] = y;
                }
            }
        }
    }
    let (mut pos, mut ban) = (own, [0u32; 32]);
    need.clear();
    for &(x, y, c, yes) in acts {
        let s = c / 4;
        let y = match y {
            None => {
                for d in c..c + 4 {
                    pos[d] = GONE;
                }
                continue;
            }
            Some(y) => y,
        };
        if !pos[4 * s..4 * s + 4].contains(&x) && !need.contains(&(x, s)) {
            need.push((x, s));
        }
        if yes {
            pos[c] = x;
        } else if pos[c] == y {
            return false;
        } else if pos[c] == HID {
            ban[c] |= 1 << y;
        }
    }
    let mut cap = [8i32; 4];
    for &o in &own {
        if o != HID {
            cap[o] -= 1;
        }
    }
    for &(x, _) in need.iter() {
        cap[x] -= 1;
    }
    if cap.iter().any(|&k| k < 0) {
        return false;
    }
    let slots = need;
    for p in 0..4 {
        for _ in 0..cap[p] {
            slots.push((p, ANY));
        }
    }
    let (mut mt, mut seen) = ([FREE; 32], [false; 32]);
    (0..32).filter(|&d| own[d] == HID).all(|d| {
        seen = [false; 32];
        aug(d, slots, &ban, &mut seen, &mut mt)
    })
}

fn main() {
    let mut s = String::new();
    io::stdin().read_to_string(&mut s).unwrap();
    let mut it = s.split_ascii_whitespace();
    let n: usize = it.next().unwrap().parse().unwrap();
    let mut acts: Vec<Act> = Vec::with_capacity(n);
    for _ in 0..n {
        let x = it.next().unwrap().parse::<usize>().unwrap() - 1;
        if it.next().unwrap() == "Q" {
            let s: usize = it.next().unwrap().parse().unwrap();
            acts.push((x, None, 4 * s - 4, false));
        } else {
            let y = it.next().unwrap().parse::<usize>().unwrap() - 1;
            let c = it.next().unwrap().as_bytes();
            let yes = it.next().unwrap() == "yes";
            acts.push((
                x,
                Some(y),
                4 * (c[0] - b'1') as usize + (c[1] - b'A') as usize,
                yes,
            ));
        }
    }
    // ok(acts[..lo]) истинно; hi — первое плохое действие или n + 1
    let (mut lo, mut hi, mut need) = (0, n + 1, Vec::with_capacity(32));
    while hi - lo > 1 {
        let mid = (lo + hi) / 2;
        if ok(&acts[..mid], &mut need) {
            lo = mid;
        } else {
            hi = mid;
        }
    }
    if hi > n {
        println!("yes");
    } else {
        println!("no\n{}", hi);
    }
}
