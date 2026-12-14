# Can 13 notes give 715 distinct four-note chords in fewer than 56 steps per octave?

Think of a clock with **m** equally spaced ticks. Mark 13 ticks as notes. Each choice of four marks is a chord. You can slide a chord around the clock, but you cannot turn the clock over.

For instance, {0,1,4,7} and {1,2,5,8} would clash: one is a one-step shift of the other. A chord that shifts **onto itself** is fine. Can we keep all 715 choices distinct on any clock with **at most 55 ticks**?

[Andrew D'Amelio's four-note table](https://github.com/andrewdamelio/every-chord-different/tree/17f51bd9833ddacbba3780115e2fe350db345e28) ends at 12 notes in 48 steps. We ask about the next entry, a₄(13). The threshold is ours, not a claim that D'Amelio posed this precise yes/no question. **56 works**. A negative answer would therefore give the exact minimum. A positive answer lowers the upper bound; it need not be optimal.

## Three problems, one open question

| ID | What to prove | Standing |
| --- | --- | --- |
| `below_56` | Exhibit a valid 13-note scale at **any** positive m < 56, or rule out **all** such m. | Open as far as the maintainer found, 14 December 2026. See the [search record](NOVELTY.md) and [unverified pilot](SEARCH.md). |
| `at_56` | 13 notes, 56 steps. [Reference proof](reference/proofs/at_56.lean). | Known upper bound, not a discovery. |
| `known_48` | 12 notes, 48 steps. [Reference proof](reference/proofs/known_48.lean). | Known example from [D'Amelio's data](https://github.com/andrewdamelio/every-chord-different/blob/17f51bd9833ddacbba3780115e2fe350db345e28/verifier/cases.json), not a claim of minimality. |

**Try a scale.** The Python checker compares all four-subsets directly. The first command checks the 56-step control. Change 56 to 55 to see a collision. Positions are numbered 0 to m−1, in any order.

```sh
python3 tools/chords.py 56 0 1 2 4 8 9 13 19 21 24 31 34 40
python3 tools/chords.py --test
python3 tools/quotients.py
```

**Try a proof.** The [statement](DistinctChords/Statements.lean) uses a [shift test](DistinctChords/Defs.lean) instead of enumerating 715 chords. For a nonzero shift t, list the notes x whose translates x+t are still notes. Fewer than four leaves no candidate. Exactly four gives one candidate: it must shift back onto itself. With five or more, choose x and three other sources avoiding x+t. Their translated chord contains x+t; the original did not. This is why just capping every difference at three would test the wrong problem.

For a positive answer use the pattern of `at_56` with the two extra modulus inequalities. For a negative one start with [the four remaining cases](SEARCH.md). There is no adjacency requirement, symmetry assumption or restriction to selected moduli in the formal question. A search log, even a completed one, cannot be submitted instead of a proof.

## Replay locally

With Lean 4.36.0, Linux, bubblewrap and Python 3.11+:

```sh
python3 tools/make_challenges.py --check
bash tools/build.sh
bash tools/build.sh Checks
python3 tools/check_answers.py
```

Both reference proofs passed the template's sandboxed paranoid comparator locally (12 s at 48, 13 s at 56; roughly 89 MiB peak child RSS reported for the combined run). These are local controls, not hosted verdicts or timing estimates for a negative proof. The script stages reference answers in a temporary copy. Only the platform writes to the real `Proofs/`.

After an answer, check it independently, repeat the novelty search and offer the verified result and attribution to [the source project](https://github.com/andrewdamelio/every-chord-different/issues). An independent reading and prior-work search have been requested. No priority claim is made.
