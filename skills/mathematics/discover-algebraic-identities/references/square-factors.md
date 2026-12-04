# Find a square factor in a quadratic algebra

Reduce expressions to $u+vx$ using the monic relation $x^2=-D$. Keep the
exact coefficient field and the map to the original expression. If a
factorisation is useful, propose $d(a+bx)^2$ and solve
$u=d(a^2-Db^2)$ and $v=2dab$ over that field. For $u=1$ over the rationals
and $v\ne0$, use $a=1$ and look for a rational solution $r=b/a$ to
$Dv r^2+2r-v=0$. The resulting factor is $d=1/(1-Dr^2)$ when defined.
Treat $v=0$, or a relation that degenerates at a specialization, directly.

The conjugate norm is $u^2+Dv^2$. It screens square-factor candidates and
relates the quadratic characters of the two conjugate values after reduction
to an odd prime field when both are nonzero. A square norm makes their
characters equal. A nonsquare norm makes them opposite. Determine the actual
character with a square-factor identity or a separate calculation.

For example, with $D=1$ and $v=12/5$, choose $r=2/3$.
Then $1+(12/5)x=(3+2x)^2/5$ in $\mathbb Q[x]/(x^2+1)$.
At odd primes admitting a root, exclude $p=5$ from reduction because of
the denominator. A zero square factor requires $x=-3/2$ and $p$ dividing
$3^2+2^2=13$. At $p=13$ the root $x=5$ gives zero and the root $x=-5$
gives 2. All remaining eligible roots have the character of 5.
The norm $169/25$ alone does not give that character.

For an identity between two offsets, compare their ratio or product in
the same source algebra. Check that each new denominator is invertible
before applying the result. For each specialization,
check that the source relation still holds. Record where the test vanishes,
where the formula is undefined, and where the character rule applies.
