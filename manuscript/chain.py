"""Exact determinants for the chain of triangles in Ganguly, Appendix A, p. 41."""
from collections import Counter
from itertools import combinations, product
from functools import reduce
from operator import xor
from verify import chow, marking

edges = ((0,1),(1,2),(2,0),(2,3),(3,4),(4,2),(4,5),(5,6),(6,4))
# Encode a polynomial by the bits of its coefficients in ascending degree.
# Thus 2 denotes t and 3 denotes 1+t.
X = [[int(i in e) for e in edges] for i in range(1, 7)] + [[0]*9]
Y = [[int(c) for c in row] for row in (
    "002222222", "133323000", "000110000", "000322313",
    "000000220", "000000022", "111111111")]


def determinant(cols):
    # Expand along successive columns, combining all terms with the same rows.
    sums = {0: 1}
    for col in cols:
        new = {}
        for mask, d in sums.items():
            for i, v in enumerate(col):
                bit = 1 << i
                if v and not (bit & mask):
                    term = (d if v & 1 else 0) ^ (d << 1 if v & 2 else 0)
                    new[mask | bit] = new.get(mask | bit, 0) ^ term
        sums = new
    return sums.get(127, 0)


def check():
    for i, j in combinations(range(7), 2):
        assert reduce(xor, (Y[j][k] for k in range(9) if X[i][k]), 0) == reduce(
            xor, (Y[i][k] for k in range(9) if X[j][k]), 0)
    counts = Counter()
    for indices in combinations(range(9), 7):
        for bits in product(range(2), repeat=7):
            cols = [tuple(row[k] for row in (Y if bit else X))
                    for k, bit in zip(indices, bits)]
            d = determinant(cols)
            assert bool(d) == chow(7, edges, marking(9, indices, bits)), (indices, bits, d)
            counts[d] += 1
    assert counts[0] == 2816 and sum(counts.values()) == 4608
    assert set(counts) == {0} | {1 << i for i in range(6)} | {3 << i for i in range(5)}
    print("X5 polynomial determinant frequencies (coefficient bits):", sorted(counts.items()))


if __name__ == "__main__":
    check()
