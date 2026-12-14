namespace DistinctChords

/-- Notes whose translates by t are again in the scale. -/
def sources (m : Nat) (s : List Nat) (t : Nat) : List Nat :=
  s.filter fun x => s.contains ((x + t) % m)

/-- A translation must not take a four-set in s to a *different* four-set in s.
    With four sources the only candidate chord must map onto itself.
    With more than four, some four-set moves: choose a source x and three
    others avoiding x+t. The latter is different from x since 0 < t < m. -/
def allowed (m : Nat) (s : List Nat) (t : Nat) : Bool :=
  let a := sources m s t
  a.length < 4 || (a.length == 4 && a.all fun x => a.contains ((x + t) % m))

/-- Representatives are pairwise distinct, in range, and need not be sorted.
    Test every nonzero translation, never a reflection. -/
def valid (n m : Nat) (s : List Nat) : Bool :=
  m > 0 && s.length == n && s.all (· < m) && s.Nodup &&
    (List.range m).all fun t => t == 0 || allowed m s t

def Fits (n m : Nat) : Prop := ∃ s : List Nat, valid n m s = true

end DistinctChords
