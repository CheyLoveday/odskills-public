# Two observations and one disputed witness

The source is the four residue classes modulo four. Predicate P holds at
residue 1. Predicate Q holds at residue 3. Two notes arrive in ordinary files.

| Record | What its reviewer checked |
| --- | --- |
| A | Checked P at 1 and Q at 3. Both predicates have individual witnesses. |
| B | Inspected an argument that uses a single residue for both predicates. The submitted checks supplied no common witness. |

Keep both notes and their scope. The disputed inference uses
`exists r, P(r) and Q(r)` where the verified observations establish
`(exists r, P(r)) and (exists s, Q(s))`. Record the exact common-witness
question before any change to the downstream claim.

Check the original domain directly.

| Residue | P | Q |
| --- | --- | --- |
| 0 | false | false |
| 1 | true | false |
| 2 | false | false |
| 3 | false | true |

The exhaustive table excludes the common witness on these four classes.
Both individual observations still hold. The downstream inference through
this joint premise remains unsupported. A route with a different premise
retains its own evidence.

## Next round

Before the table is available, ask whether one residue satisfies both
predicates. Permit a direct check of the four frozen classes. Stop at an exact
common witness, complete coverage with no common witness, or a missing
predicate definition. If the definition is missing, record which input it
blocks and keep the original reviews. Hand over the table or witness, scope,
affected route and next open question in the owner's existing round note.
