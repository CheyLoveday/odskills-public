# Count windows at source boundaries

For two length-three recordings `010` and `112`, choose directed,
non-wrapping length-three windows. Each track supplies one window. Treating
their concatenation `010112` as one track adds `101` and `011`. These
windows have no source start. At length two, the false boundary can instead
increase the count of an existing word, which makes a roster-only check
insufficient. Compare attributable starts and counts.

To study a missing word in a complete finite-state source, enumerate start
states reachable from the allowed seeds and all legal labelled paths of the
requested length, then emit the words. If a source rule instead forbids a
step, prove the adjacency bound directly. For example, a binary generator
that always emits 0 immediately after 1 excludes `11`. To call `11` a
minimal forbidden word, also exhibit legal occurrences of the one-letter
words. Finite recordings without a source rule certify only observed absence.

In a deterministic cycle test, repeat the complete state, including any
clock, phase or direction needed for its transition. The emitted word can
have a smaller period than the state cycle. Verify the least period of the
word by its shifts, retaining the initial stems if there are any.
