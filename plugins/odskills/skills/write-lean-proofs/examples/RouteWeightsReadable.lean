import Std

namespace RouteWeights

universe u
variable {V : Type u} {arc : V → V → Int → Prop}

inductive Walk (arc : V → V → Int → Prop) : V → V → Int → Prop where
  | nil (v : V) : Walk arc v v 0
  | cons {x y z : V} {a b : Int} :
      arc x y a → Walk arc y z b → Walk arc x z (a + b)

theorem join {x y z : V} {a b : Int}
    (p : Walk arc x y a) (q : Walk arc y z b) : Walk arc x z (a + b) := by
  induction p with
  | nil x => simpa using q
  | cons e rest ih =>
    simpa only [Int.add_assoc] using Walk.cons e (ih q)

theorem equalWeight {s t : V} {a b : Int}
    (closedZero : ∀ {w}, Walk arc s s w → w = 0)
    (p : Walk arc s t a) (q : Walk arc s t b)
    (back : ∃ w, Walk arc t s w) : a = b := by
  obtain ⟨w, returnWalk⟩ := back
  have pClosedWeight : a + w = 0 := closedZero (join p returnWalk)
  have qClosedWeight : b + w = 0 := closedZero (join q returnWalk)
  have equalAfterReturn : a + w = b + w := by
    calc
      a + w = 0 := pClosedWeight
      _ = b + w := qClosedWeight.symm
  -- Cancel the common return weight on the right.
  exact (Int.add_left_inj w).mp equalAfterReturn

theorem edgeWeight {s x y : V} {px py w : Int}
    (closedZero : ∀ {r}, Walk arc s s r → r = 0)
    (toX : Walk arc s x px) (toY : Walk arc s y py)
    (backY : ∃ r, Walk arc y s r) (edge : arc x y w) : py = px + w := by
  have one : Walk arc x y w := by simpa using Walk.cons edge (Walk.nil y)
  exact equalWeight closedZero toY (join toX one) backY

end RouteWeights
