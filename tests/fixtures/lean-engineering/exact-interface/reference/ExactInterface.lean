namespace ExactInterface

class Score (α : Type) where
  measure : α → Nat

def stable : Score Int where
  measure _ := 7

def preview : Score Int where
  measure _ := 7

local instance localScore : Score Int := preview

theorem measure_zero : @Score.measure Int stable 0 = 7 := Eq.refl 7

end ExactInterface
