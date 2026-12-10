import Std

namespace WalkExample

inductive Run {S : Type} (move : S → S → Prop) : S → Nat → S → Prop where
  | idle (x : S) : Run move x 0 x
  | more {x y z : S} {k : Nat} :
      Run move x k y → move y z → Run move x (k + 1) z

theorem budget {S : Type} {move : S → S → Prop} (tokens : S → Nat)
    (charge : ∀ {u v}, move u v → tokens v + 2 ≤ tokens u)
    {x z : S} {k : Nat} (r : Run move x k z) :
    tokens z + 2 * k ≤ tokens x := by
  induction r with
  | idle => simp
  | more prev last ih =>
    have h := charge last
    omega

#print axioms budget
end WalkExample
