import random

from .src.hybrid_merge import hybrid_merge
from .tests.benchmarks import IT_Bound

M = sorted([random.randint(0, 1000000) for _ in range(100)])
N = sorted([random.randint(0, 1000000) for _ in range(200)])

merged, comparisons = hybrid_merge(M, N)

if merged == sorted(M + N):
    print("correct merge!")
    print(f"IT_Bound: {IT_Bound(len(M), len(N))}")
    print(f"comparison count: {comparisons}")