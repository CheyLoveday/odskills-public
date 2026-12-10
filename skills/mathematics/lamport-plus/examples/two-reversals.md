# When do two reversible moves undo themselves?

**Theorem.** Let $f$ and $g$ be moves on a set. Each move undoes itself when
performed twice. Suppose the moves commute, meaning that doing $f$ then $g$
has the same effect as doing $g$ then $f$. A round consists of doing $f$
then $g$. Two rounds return every starting point to itself.

**Proof.** Write down the moves in the order you do them. Two rounds give
$f,g,f,g$. The middle $g,f$ may trade places because the moves commute.
Now the moves are $f,f,g,g$. The first pair returns you to your starting
point and the second pair does the same. This works from any starting point.

**Why the middle swap matters.** On the set $\{0,1,2\}$, let $f$ swap $0$
and $1$, and let $g$ swap $1$ and $2$. Each leaves the third point fixed.
Starting at $0$, the first round takes you through $1$ to $2$. In the
second round $f$ fixes $2$ and $g$ takes it to $1$. Both individual moves
undo themselves, yet these two rounds take $0$ to $1$.

## Back at the sources

The scratch note said “do both moves twice and each cancels.” Its gap was
the order of the middle moves. The formal statement supplies the missing
commutation hypothesis. Its expression $g(f(g(f(x))))$ records the same
four moves, read from the inside out. The first rewrite exchanges the middle
moves at the point $f(x)$. The next two rewrites cancel the adjacent pairs.
[Lean source for the theorem](TwoReversals.lean)

## Try it on a different round

After doing $f$ then $g$, a player tries to return by doing $g$ then $f$.
Which of the original hypotheses does this return trip need? Justify your
answer by writing the four moves in order.
