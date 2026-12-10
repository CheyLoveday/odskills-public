import Init

namespace DecoderAgreement

universe u v
variable {A : Type u} {B : Type v}

theorem agreeOnEncoding
    (encode : A → B) (left right : B → A)
    (left_recovers : ∀ a : A, left (encode a) = a)
    (right_recovers : ∀ a : A, right (encode a) = a)
    (a : A) : left (encode a) = right (encode a) :=
  (left_recovers a).trans (right_recovers a).symm

theorem agreeOnEncodedMessage
    (encode : A → B) (left right : B → A)
    (left_recovers : ∀ a : A, left (encode a) = a)
    (right_recovers : ∀ a : A, right (encode a) = a)
    (b : B) (encoded : ∃ a : A, encode a = b) : left b = right b := by
  obtain ⟨a, ha⟩ := encoded
  rw [← ha]
  exact agreeOnEncoding encode left right left_recovers right_recovers a

theorem offImageCounterexample :
    ∃ (encode : Bool → Option Bool) (left right : Option Bool → Bool),
      (∀ a, left (encode a) = a) ∧
      (∀ a, right (encode a) = a) ∧
      (∃ b, (¬ ∃ a, encode a = b) ∧ left b ≠ right b) := by
  refine ⟨some, (fun b => b.getD false), (fun b => b.getD true), ?_, ?_, ?_⟩
  · exact fun a => (rfl : (some a).getD false = a)
  · exact fun a => (rfl : (some a).getD true = a)
  · refine ⟨none, ?_, ?_⟩
    · intro encoded
      obtain ⟨a, ha⟩ := encoded
      cases ha
    · intro same
      cases same

end DecoderAgreement
