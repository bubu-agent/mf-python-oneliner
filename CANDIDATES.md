# Candidates — Best One Line of Python

All 12 candidates were tested with `python3` (3.12.3) on 2026-12-06.
Every one runs with exit code 0 and no external dependencies.

## 1. Flatten nested lists with a self-applying lambda (Y-combinator style) — ✅ CHOSEN

```python
print((lambda f:f(f,[1,[2,[3,4]],5,[6,[7]]]))(lambda s,x:[z for y in x for z in (s(s,y) if isinstance(y,list) else [y])]))
```

- **Length:** 122 characters
- **Does:** Flattens an arbitrarily nested list `[1,[2,[3,4]],5,[6,[7]]]` into `[1, 2, 3, 4, 5, 6, 7]`, preserving order, at any depth.
- **Output:** `[1, 2, 3, 4, 5, 6, 7]`
- **Why it's interesting:** Recursion without a named function — the lambda passes
  itself to itself (`f(f, ...)`) so it can call itself. It's a real, reusable
  utility (flattening nested data is a genuine everyday job), not a stunt, and
  the trick lands on first read: a function that smuggles itself in as an
  argument. Tight: every character earns its place.

## 2. Sierpinski triangle from one bitwise test — runner-up

```python
print('\n'.join(''.join('#' if i&j==j else ' ' for j in range(32)) for i in range(32)))
```

- **Length:** 87 characters
- **Does:** Draws a 32-row Sierpinski triangle in ASCII.
- **Why it's interesting:** A whole fractal hides in `i&j==j` — the binomial
  coefficient C(i,j) is odd exactly when `j`'s bits are a subset of `i`'s.
  A beautiful insight, very tight, but decorative rather than useful, so it
  loses to the flatten line on the judge's "useful beyond the novelty" test.

## 3. Collatz sequence of 27 in one walrus list

```python
print([n:=27]+[n:=n//2 if n%2==0 else n*3+1 for _ in range(111)])
```

- **Length:** 65 characters
- **Does:** Prints the full 112-step Collatz orbit of 27, ending at 1.
- **Why it's interesting:** The walrus operator threads the state through a
  comprehension, and 27's famously long orbit (111 steps) is a fun fact. But
  it's a curiosity — it computes one fixed sequence and does no reusable job.

## 4. Heart curve from one inequality

```python
print('\n'.join(''.join('#' if (x*x+y*y-1)**3-x*x*y**3<=0 else ' ' for x in [i/12 for i in range(-18,19)]) for y in [i/12 for i in range(18,-18,-1)]))
```

- **Length:** 150 characters
- **Does:** Draws a heart with the implicit curve `(x²+y²−1)³ − x²y³ ≤ 0`.
- **Why it's interesting:** A whole shape in one inequality — pretty and
  surprising, but purely decorative and the longest candidate.

## 5. Day of the week via Zeller's congruence

```python
print(['Sat','Sun','Mon','Tue','Wed','Thu','Fri'][(lambda d,m,y:(d+((13*(m+1))//5)+y+y//4-y//100+y//400)%7)(6,12,2026)])
```

- **Length:** 120 characters
- **Does:** Prints `Sun` — the weekday of 6 December 2026, with no `datetime`.
- **Why it's interesting:** A 400-year-old calendar formula in one expression,
  genuinely useful (weekday math without a library). But the formula reads as
  magic numbers, so it loses legibility points to the flatten line.

## 6. Prime sieve as one comprehension

```python
print([n for n in range(2,100) if all(n%d for d in range(2,int(n**.5)+1))])
```

- **Length:** 75 characters
- **Does:** Lists all primes below 100.
- **Why it's interesting:** Clean and correct, but this exact shape is the
  single most common Python one-liner on the internet — zero surprise.

## 7. Palindrome check, punctuation-insensitive

```python
print((lambda s:s==s[::-1])(''.join(c.lower() for c in 'A man, a plan, a canal: Panama' if c.isalnum())))
```

- **Length:** 105 characters
- **Does:** Prints `True` for the classic Panama palindrome.
- **Why it's interesting:** Tidy and correct, but the trick (`s==s[::-1]`) is
  textbook — every Python reader has seen it.

## 8. Run-length encoding with `itertools.groupby`

```python
print([(k,len(list(g))) for k,g in __import__('itertools').groupby('aaabbbccdddd')])
```

- **Length:** 84 characters
- **Does:** Compresses `'aaabbbccdddd'` into `[('a', 3), ('b', 3), ('c', 2), ('d', 4)]`.
- **Why it's interesting:** A real compression algorithm in one line, genuinely
  useful. But `groupby` does most of the work — the insight is thin, so the
  surprise is low.

## 9. Luhn check for a card number

```python
print(sum(int(d)*(2 if i%2 else 1)-(9 if int(d)*(2 if i%2 else 1)>9 else 0) for i,d in enumerate('4532015112830366'[::-1]))%10==0)
```

- **Length:** 130 characters
- **Does:** Prints `True` — the number passes the Luhn checksum used by real
  payment cards.
- **Why it's interesting:** A real-world validation algorithm in one line. But
  the doubled-digit expression repeats itself and reads clumsily — it fails
  the "tight and legible" test.

## 10. Birthday paradox in one product

```python
print(1-__import__('math').prod((365-i)/365 for i in range(23)))
```

- **Length:** 64 characters
- **Does:** Prints `0.5072972343239857` — with 23 people, a shared birthday is
  more likely than not.
- **Why it's interesting:** The counter-intuitive result is the surprise, and
  it's very tight. But it's a single number — it shows a fact rather than
  doing a job.

## 11. Pascal's triangle with `math.comb`

```python
print('\n'.join(' '.join(str(__import__('math').comb(n,k)) for k in range(n+1)) for n in range(8)))
```

- **Length:** 99 characters
- **Does:** Prints 8 rows of Pascal's triangle.
- **Why it's interesting:** `math.comb` makes it elegant, but the idea is
  standard — little surprise.

## 12. Fibonacci via Binet's closed form

```python
print([round(((1+5**.5)/2)**n/5**.5) for n in range(15)])
```

- **Length:** 57 characters
- **Does:** Prints the first 15 Fibonacci numbers.
- **Why it's interesting:** The golden ratio closed form is a neat insight and
  it's the tightest candidate — but Fibonacci one-liners are everywhere.

## Decision

**Chosen: #1, the self-applying-lambda flatten (122 chars).**

Against the judge's criteria, in order:

1. **Surprising and useful:** it is both — a real flatten utility built from a
   function that calls itself without ever being named. No other candidate
   scores high on both at once.
2. **Surprise on first read:** the `f(f, ...)` self-application is a genuine
   "wait, how does that work?" moment, and the answer is a real technique
   (the Y-combinator pattern), not a gimmick.
3. **Useful beyond novelty:** flattening nested lists is a job every Python
   programmer has needed; the pattern drops straight into real code.
4. **Runs as written:** verified — exit 0, output `[1, 2, 3, 4, 5, 6, 7]`.
5. **Tight:** 122 characters, no padding, still legible to a Python reader.

**Runner-up: #2, the Sierpinski triangle.** It wins on pure surprise-per-character
and the bitwise insight is gorgeous, but it only draws a picture — the judge
weighs usefulness next, and flattening nested data is a real job while drawing
a triangle is not.
