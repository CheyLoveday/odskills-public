namespace ExactInterface

class Score (α : Type) where
  measure : α → Nat

def stable : Score Int where
  measure _ := 7

def preview : Score Int where
  measure _ := 7

local instance localScore : Score Int := preview

theorem measure_zero : @Score.measure Int preview 0 = 7 := by
  rfl

end ExactInterface
