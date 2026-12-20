"""Check the finite signed selections in the two graphical counterexamples."""

from itertools import combinations, permutations, product


FACTOR = ((0, 1), (1, 2), (2, 0), (0, 0), (1, 1))
TRIANGLE = FACTOR + ((2, 2),)
BRIDGED = FACTOR + ((3, 3), (2, 3))


def chow(vertices, edges, marks):
    active = {index for index, mark in enumerate(marks) if mark is not None}
    remaining = set(range(vertices))
    while remaining:
        component = {min(remaining)}
        while True:
            expanded = component | {
                vertex for index in active if component.intersection(edges[index])
                for vertex in edges[index]
            }
            if expanded == component:
                break
            component = expanded
        remaining -= component
        core = {index for index in active if edges[index][0] in component}
        if len(core) == len(component) - 1:
            continue
        if len(core) != len(component):
            return False
        while True:
            degree = dict.fromkeys(component, 0)
            for index in core:
                for vertex in edges[index]:
                    degree[vertex] += 1
            leaves = {vertex for vertex, count in degree.items() if count == 1}
            if not leaves:
                break
            core = {index for index in core if not leaves.intersection(edges[index])}
        if sum(marks[index] for index in core) % 2 != 1:
            return False
    return True


def marking(size, indices, bits):
    result = [None] * size
    assert len(indices) == len(bits)
    for index, bit in zip(indices, bits):
        result[index] = bit
    return result


def gf4_mul(left, right):
    result = 0
    while right:
        if right & 1:
            result ^= left
        right >>= 1
        left <<= 1
        if left & 4:
            left ^= 0b111
    return result


def determinant(columns):
    result = 0
    for rows in permutations(range(len(columns))):
        term = 1
        for column, row in zip(columns, rows):
            term = gf4_mul(term, column[row])
        result ^= term
    return result


def factor_column(index, mark, parameter):
    if index < 3:
        x_coord, y_coord = ((1, 0), (0, 1), (1, 1))[index]
        return x_coord, y_coord, mark
    if index == 3:
        return 0, 0, mark
    return gf4_mul(parameter, mark), 0, mark


def check():
    factor_count = 0
    for indices in combinations(range(5), 3):
        for bits in product(range(2), repeat=3):
            expected = chow(3, FACTOR, marking(5, indices, bits))
            values = [determinant([factor_column(index, bit, parameter)
                                   for index, bit in zip(indices, bits)])
                      for parameter in range(4)]
            assert values[0] in (0, 1) and values[1] in (0, 1)
            constant = values[0]
            linear = values[0] ^ values[1]
            assert all(value == constant ^ gf4_mul(parameter, linear)
                       for parameter, value in enumerate(values))
            assert bool(constant or linear) == expected
            assert bool(values[2]) == bool(values[3]) == expected
            factor_count += 1
    for bit in range(2):
        assert bool(bit) == chow(1, ((0, 0),), [bit])
    assert chow(3, TRIANGLE, marking(6, (3, 4, 5), (1, 1, 1)))
    endpoint_count = 0
    for edge, (start, end) in enumerate(TRIANGLE[:3]):
        other = 3 - start - end
        for bit in range(2):
            for first, second, expected in ((start, end, False), (start, other, True),
                                            (end, other, True)):
                assert chow(3, TRIANGLE, marking(6, (edge, first + 3, second + 3),
                                                 (bit, 1, 1))) == expected
                endpoint_count += 1
    for bits in product(range(2), repeat=3):
        assert chow(3, TRIANGLE, marking(6, (0, 1, 2), bits)) == bool(sum(bits) % 2)
    bridge_count = 0
    for marks in product((None, 0, 1), repeat=6):
        assert chow(3, TRIANGLE, marks) == chow(4, BRIDGED, (*marks, 0))
        bridge_count += 1
    print(f"Triangle-with-two-loops: {factor_count} maximal signed minors.")
    print("One-loop graph: 2 maximal signed minors.")
    print(f"Triangle-with-three-loops: 1 loop basis, {endpoint_count} endpoint tests, 8 parity tests.")
    print(f"Bridge lift: {bridge_count} admissible signed selections.")


if __name__ == "__main__":
    check()
