---
name: discover-algebraic-identities
description: Discover exact factorizations, norm and square-class identities, or parameterized relations from arithmetic expressions, recurrences or exact data. Use to generate and prove a candidate identity with its domain and exceptional cases. For a supplied identity whose validity alone is at issue, use mathematical proof or audit guidance.
---

# Discover algebraic identities

## When to use

Use this workflow when a family of values suggests an exact relation and the
relation itself is unknown.

## Inputs

An existing expression, source recurrence or reproducible exact rows. Record
the parameter domain, allowed operations, exceptional values and intended use.

## Procedure

1. Choose coordinates that expose the pattern. Try a natural origin, a primitive
   generator, conjugation, a recurring algebraic relation or a source equation
   that reduces expression degree. Derive the new expression from the source
   and retain every specialization guard.
2. Search a bounded family of candidates. Compare structured bases by exact
   coefficient matching, factor polynomials over the declared ring, or seek a
   square class using norms and pairwise ratios. Use samples or interpolation to
   propose a formula and record the search limits. For modular offsets in a
   quadratic algebra, see [the square-factor method](references/square-factors.md).
3. Prove each surviving identity in the stated ring, field or quotient by exact
   reduction or a recurrence with base cases. Where an inverse occurs, verify
   it exists on the claimed domain. For a zero factor or a singular parameter,
   return to the original expression before assigning a value or character.
4. Test a fresh parameter, a boundary and any exceptional case. If a symbolic
   proof is still open, take a held-out sample outside the fitted range and
   retain the precise candidate and its unsupported step. For applications to
   congruences or characters, check whether the conclusion uses sign, nonzero
   value, a particular root or both roots.

## Outputs

Return the original and reduced expressions, candidate family, exact identity
or failing instance, specialization rules, and one independently checkable
application.

## Verification

Reduce the candidate independently after clearing denominators on the stated
domain. Before using it, check a held-out value and every zero or singular case
that could change the conclusion.
A density statement for admissible parameters needs its own argument.

## Stop

Stop at the requested identity or the first explicit open
obligation.
