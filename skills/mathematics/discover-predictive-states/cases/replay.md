# A two-action machine

All 16 bit tuples $(a,b,c,d)$ are initial states. The observation is
$a$. The action `step` is always enabled and sends
$(a,b,c,d)$ to $(b,a,1-c,d)$. The action `fire` is enabled precisely when
$c=1$, and then sends $(a,b,c,d)$ to $(a,b,c,1-d)$.
Whether an action is enabled is observable. Find the smallest number of
predictive states that preserves the observation after any legal sequence and
the permitted actions at every stage. Give the induced rules and concrete
distinguishing actions for splits.

Which part of the argument would fail if `fire` were merely unrecorded at
some states and no rule for its enabledness or successor were supplied?
