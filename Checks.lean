import DistinctChords

open DistinctChords

-- The augmented triad analogy: a four-note chord may stabilise itself.
example : valid 4 8 [0,2,4,6] = true := by decide +kernel
example : valid 4 8 [6,4,2,0] = true := by decide +kernel
-- Two distinct four-subsets differing by one semitone.
example : valid 5 8 [0,1,2,3,4] = false := by decide +kernel
-- With two half-turn pairs the shared four-set is fixed, not a collision.
example : allowed 12 [0,1,6,7,10] 6 = true := by decide +kernel
-- Six common tones, even if their collection is invariant, have moved subsets.
example : allowed 12 [0,1,2,6,7,8] 6 = false := by decide +kernel
-- Wrapping, repeated, missing, and out-of-range notes.
example : allowed 8 [6,7,0,1,2] 1 = false := by decide +kernel
example : valid 4 8 [0,1,2,2] = false := by decide +kernel
example : valid 4 8 [0,1,2,8] = false := by decide +kernel
example : valid 13 55 [] = false := by decide +kernel
example : valid 4 0 [0,1,2,3] = false := by decide +kernel
example : valid 13 56 [0,1,2,4,8,9,13,19,21,24,31,34,40] = true := by decide +kernel
example : valid 13 55 [0,1,2,4,8,9,13,19,21,24,31,34,40] = false := by decide +kernel
