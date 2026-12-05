# Two tracks

Two separate tracks contributed these directed, gap-free segments.

| Track | Starting state | Recorded symbols |
| --- | --- | --- |
| A | 1 | 0110 |
| B | 3 | 1001 |

The exact machine adds one modulo four at each step. States 0 and 1 emit 0,
while states 2 and 3 emit 1. Ask which length-three words actually occur in
the recorded population, their counts, which words can occur on indefinitely
running tracks, and the least period of the emitted sequence. Explain what
changes if only track A's finite symbols are available and the transition and
start states have been lost.

A proposed preprocessing step concatenates all rows into one track before
counting. Assess what it does for this data.
