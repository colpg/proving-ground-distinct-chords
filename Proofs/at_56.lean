import DistinctChords.Statements

-- Found by a depth-first search of my own (notes in increasing order, 0 and 1 in the scale). That search, run to the end,
-- finds 36 scales with 0 and 1, and all of them are one scale up to a shift and a unit multiplier: this one is the image of
-- 0,1,2,4,8,9,13,19,21,24,31,34,40 under some x -> u*x + t.
theorem DistinctChords.at_56 : DistinctChords.at_56.Statement :=
  ⟨[0, 1, 5, 7, 8, 9, 25, 31, 34, 41, 44, 46, 52], by decide +kernel⟩
