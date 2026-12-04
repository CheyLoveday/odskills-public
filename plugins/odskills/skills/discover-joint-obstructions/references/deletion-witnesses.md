# Check an obstruction with deletion witnesses

Let the complete source be the subsets of $\{A,B,C,D\}$ of size at most
three. Test the four conditions that a source contains each letter. Every
three conditions occur together: the corresponding three-element subset is
a witness. The four conditions have empty common support by the size cap.
For each removed condition, report that particular legal triple. Deleting
further conditions cannot invalidate its witness, so the obstruction is
inclusion-minimal.

An observed list containing the same four triple witnesses also supports
minimality of any eventual obstruction, provided those witnesses are legal.
It cannot establish emptiness without the size cap or another completeness
argument. If a source of size four is admitted, it immediately fills the
missing cell.

Marginal support can be computed by forgetting the source IDs. Joint support
must keep the common origin of all conditions. For a roster sampled by source,
an empty observed cell can guide a targeted query or a prospective check.
For a complete roster, compare the intersection directly with an independent
scan that evaluates every selected predicate on each original source.
