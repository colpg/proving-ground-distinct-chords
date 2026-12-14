import DistinctChords

/-- All smaller moduli, not just 55. -/
abbrev DistinctChords.below_56.Statement : Prop :=
  ∃ m : Nat, 0 < m ∧ m < 56 ∧ DistinctChords.Fits 13 m

abbrev DistinctChords.at_56.Statement : Prop := DistinctChords.Fits 13 56

abbrev DistinctChords.known_48.Statement : Prop := DistinctChords.Fits 12 48
