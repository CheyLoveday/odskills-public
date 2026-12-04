namespace TwoReversals

universe u

theorem twice {X : Type u} (f g : X → X)
    (undoF : ∀ x, f (f x) = x) (undoG : ∀ x, g (g x) = x)
    (swap : ∀ x, f (g x) = g (f x)) (x : X) :
    g (f (g (f x))) = x := by
  rw [swap (f x), undoF x, undoG x]

end TwoReversals
