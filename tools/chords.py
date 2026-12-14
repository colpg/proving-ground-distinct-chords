"""Verify a scale by comparing actual four-subsets, not pair counts. Python 3.10+."""
import argparse
from itertools import combinations
from math import comb

PUBLISHED = (0, 1, 2, 3, 5, 9, 13, 22, 25, 32, 37, 43)
CONTROL = (0, 1, 2, 4, 8, 9, 13, 19, 21, 24, 31, 34, 40)


def collision(m, notes):
    """Only translations: try all four possible choices of the note sent to zero."""
    seen = {}
    for chord in combinations(sorted(notes), 4):
        key = min(tuple(sorted((x - origin) % m for x in chord)) for origin in chord)
        if key in seen:
            return seen[key], chord
        seen[key] = chord
    return None


def overlaps_ok(m, notes):
    # Translation criterion from the Lean definition, for differential tests.
    for t in range(1, m):
        a = {x for x in notes if (x+t) % m in notes}
        if len(a) > 4 or (len(a) == 4 and {(x+t) % m for x in a} != a):
            return False
    return True


def test():
    if not __debug__:
        raise SystemExit("Run the test without -O")
    count = 0
    for m in range(1, 13):
        for k in range(m+1):
            for notes in combinations(range(m), k):
                assert (collision(m, notes) is None) == overlaps_ok(m, set(notes)), (m, notes)
                count += 1
    assert collision(48, PUBLISHED) is None
    assert collision(56, CONTROL) is None
    assert collision(55, CONTROL) is not None
    assert collision(8, [0, 2, 4, 6]) is None
    assert collision(8, [6, 7, 0, 1, 2]) is not None
    print(f"{count} subsets agree with the overlap test; 48/56 controls and boundary tests passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("m", nargs="?", type=int, help="steps per octave (1..56)")
    parser.add_argument("notes", type=int, nargs="*", help="13 distinct pitches in 0..m-1")
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args()
    if args.test:
        if args.m is not None:
            parser.error("choose a scale OR --test")
        return test()
    m, notes = args.m, args.notes
    if m is None or not 1 <= m <= 56:
        parser.error("give m between 1 and 56")
    if len(notes) != 13 or len(set(notes)) != 13 or not all(0 <= x < m for x in notes):
        parser.error("supply exactly thirteen distinct residues in 0..m-1")
    clash = collision(m, notes)
    if clash:
        first, second = clash
        shift = next(t for t in range(1,m) if {(x+t) % m for x in first} == set(second))
        raise SystemExit(f"collision: {first} shifted by {shift} gives {second}")
    print(comb(len(notes), 4), "distinct chords.", "Candidate below 56!" if m < 56 else "Control only.")


if __name__ == "__main__":
    main()
