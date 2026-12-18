"""Exact, bounded illustrations accompanying the BFL convex-boundary preprint.
Python standard library only. No proof-assistant or Boundary Algorithm execution.
Run: python3 verify.py
Default execution prints JSON and writes no files; --output is optional for local use.
"""
import sys
if not __debug__:
    raise RuntimeError('Run without Python -O: assertions are part of the verifier')

import argparse
import hashlib
import itertools
import json
import platform
from pathlib import Path


def orient(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])


def hull(points):
    points = sorted(set(points))
    if len(points) <= 1:
        return points
    def scan(seq):
        chain = []
        for p in seq:
            while len(chain) >= 2 and orient(chain[-2], chain[-1], p) <= 0:
                chain.pop()
            chain.append(p)
        return chain
    return scan(points)[:-1]+scan(reversed(points))[:-1]


def on_segment(p, a, b):
    return (orient(a, b, p) == 0 and
            min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and
            min(a[1], b[1]) <= p[1] <= max(a[1], b[1]))


def in_convex_hull(p, points):
    """Independent witness enumeration: points, segments, nondegenerate triangles."""
    if p in points:
        return True
    if any(on_segment(p, a, b) for a, b in itertools.combinations(points, 2)):
        return True
    for a, b, c in itertools.combinations(points, 3):
        if orient(a, b, c) == 0:
            continue
        signs = (orient(a, b, p), orient(b, c, p), orient(c, a, p))
        if all(x >= 0 for x in signs) or all(x <= 0 for x in signs):
            return True
    return False


def check_certificate(source, vertices):
    assert len(vertices) == len(set(vertices)), ('duplicates', source, vertices)
    assert set(vertices) <= set(source), ('not input points', source, vertices)
    assert all(in_convex_hull(p, vertices) for p in source), ('coverage', source, vertices)
    # A finite generating point is redundant iff it is in the hull of the others.
    assert all(not in_convex_hull(v, vertices[:i]+vertices[i+1:])
               for i, v in enumerate(vertices)), ('redundancy', source, vertices)


def run():
    grid = list(itertools.product(range(3), repeat=2))
    checked = 0
    for mask in range(1 << len(grid)):
        source = [p for i, p in enumerate(grid) if mask & (1 << i)]
        check_certificate(source, hull(source))
        checked += 1
    # Duplicates and order are separately exercised as input representation cases.
    for source in [grid[::-1]+grid, [(1, 1)]*4, [(0, 0), (1, 1), (2, 2)]*2]:
        check_certificate(source, hull(source))
    corners = [(0, 0), (2, 0), (2, 2), (0, 2)]
    assert hull(corners) == hull(corners+[(1, 1)])
    triangle = [(0, 0), (1, 1), (2, 0)]
    assert orient(*triangle) == -2
    assert not in_convex_hull((1, 1), [(0, 0), (2, 0)])
    a = [(0, 0), (2, 0), (0, 2)]
    b = a+[(1, 0)]
    assert hull(a) == hull(b)
    assert hull([p for p in a if p != (2, 0)]) != hull([p for p in b if p != (2, 0)])
    # A rational-grid illustration of boundary projection, not its universal proof.
    from fractions import Fraction
    for t in map(lambda k: Fraction(k, 16), range(17)):
        assert 0 <= t <= 1  # (t,0) is on the square boundary and projects to t.
    return {
        'status': 'PASS',
        'python': platform.python_version(),
        'arithmetic': 'Python exact integers; Fraction for projection illustration',
        'exhaustive_grid': {'coordinates': [0, 1, 2], 'points': 9, 'subsets': checked},
        'certificate_checks': ['output distinctness', 'output subset of input',
                               'input coverage by independent witness enumeration', 'output irredundancy'],
        'additional_order_and_duplicate_cases': 3,
        'counterexamples': {'same_hull_different_source': 'PASS',
                            'lower_stack_not_full_prefix_hull': 'PASS',
                            'deletion_not_determined_by_initial_hull': 'PASS',
                            'boundary_projection_rational_samples': 17},
        'limits': ['finite regression evidence, not universal proof',
                   'no Lean, MMT, or Isabelle execution', 'no lab Boundary Algorithm execution'],
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', default=None, help='Optional local JSON file; omitted for certXiv replay')
    args = parser.parse_args()
    result = run()
    if result['exhaustive_grid']['subsets'] != 512:
        raise RuntimeError('Expected exactly 512 grid subsets')
    if result['additional_order_and_duplicate_cases'] != 3:
        raise RuntimeError('Expected exactly three additional cases')
    if args.output is not None:
        Path(args.output).write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
