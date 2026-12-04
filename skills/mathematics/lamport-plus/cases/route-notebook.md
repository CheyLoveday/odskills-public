# Notebook

A device moves between stations along directed arrows, each marked by an
integer reading. Repeating an arrow is allowed. Its reading is added each
time. Starts and ends are recorded at the stations.

Notation in my rough note: the reading at a station ought to be the sum
from s to that station. Then an arrow reading is a difference between the two
station readings. “Stick the same tail on” was my explanation in the margin.
I wrote “validated on the device because the round-trip test gave zero”.

The confirmed arrows, with their readings, are s → v (2), v → s (−2),
v → t (3), s → w (1), w → t (4). Other arrows are possible. We observed
the walk s → v → s with total zero. Two measured walks from s to t both
totalled five. There is no record of a walk from t to s. No additional
device specification or verification receipt is supplied.

# Request

Explain the mathematics in RouteWeights.lean to a reader who knows directed
graphs, addition and elementary proofs but no Lean. Give them the core idea
and proof for the station-reading rule, and say exactly how much of the
notebook's device claim follows from the records. Give the reader a short
way to find the decisive steps in the formal file if they later need to.
