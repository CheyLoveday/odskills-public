# Build a quotient by partition refinement

For each state, write its current output and for each legal action the
class of its successor. For a partially defined but fully known system,
include a marker for disabled actions. A missing record requires a
separate unknown status. Begin with observation classes, split equal-class
states by this signature, and repeat until the partition is stable. All
transitions must use the same previous partition at each round if claiming
its depth as a distinguishing length.

For example, let the full states be bits $(a,b,c)$, observe $a$ and allow
one action sending $(a,b,c)$ to $(a\mathbin{\mathrm{xor}}b,b,1-c)$.
Keeping $a$ alone fails for two states that agree in $a$ and disagree in
$b$. One action distinguishes them. The pair $(a,b)$ is stable under the
induced action $(a,b)\mapsto(a\mathbin{\mathrm{xor}}b,b)$, and $c$ is
irrelevant at every finite horizon. Assuming all full states are reachable,
the four classes are minimal because a different $a$ is immediately
distinguishable and a different $b$ is distinguishable after one action.

On a complete finite deterministic system the refinement halts because a
strict split increases the number of classes. Induction on action words
shows that equivalent states in the stable partition have the same outputs
and enable the same tests. Each split preserves only distinctions witnessed
by a finite word or a legality difference. If transitions are nondeterministic
or stochastic, first specify the required trace, branching or distributional
semantics. The deterministic criterion alone does not establish the correct
notion of minimality in those models.
