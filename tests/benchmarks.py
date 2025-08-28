import math
import random

from ..src.hybrid_merge import hybrid_merge

from ..src.other_mergers.hwang_lin import hwang_lin
from ..src.other_mergers.recursive_binary import recursive_binary
from ..src.other_mergers.two_pointer import two_pointer

def IT_Bound(m, n):
    return m*math.log2(1 + n/m) + n*math.log2(1 + m/n) if m and n else 0

algorithms = [hybrid_merge, 
              hwang_lin, 
              recursive_binary,
              two_pointer]

random.seed(1)
general_benchmark_suite = [
    #1) Random values; n/m = 2
    (sorted([random.randint(0, 10**6) for _ in range(5000)]), 
     sorted([random.randint(0, 10**6) for _ in range(10000)])),
    #2) Random values; n/m = 1
    (sorted([random.randint(0, 10**6) for _ in range(1000)]), 
     sorted([random.randint(0, 10**6) for _ in range(1000)])),
    #3) Interwoven values; n/m = 1
    ([2*i for i in range(1000)], 
     [2*i + 1 for i in range(1000)]),
    #4) Random values; n/m = n
    ([random.randint(0, 10**6)], 
     sorted([random.randint(0, 10**6) for _ in range(2**18)])),
    #5) Random values; n/m = 10
    (sorted([random.randint(0, 10**6) for _ in range(100)]), 
     sorted([random.randint(0, 10**6) for _ in range(1000)])),
    #6) Random values; n/m = 100
    (sorted([random.randint(0, 10**6) for _ in range(100)]), 
     sorted([random.randint(0, 10**6) for _ in range(10000)])),
    #7) Random values; awkward n/m
    (sorted([random.randint(0, 10**6) for _ in range(2918)]), 
     sorted([random.randint(0, 10**6) for _ in range(5291)])),
    #8) Random values; awkward n/m
    (sorted([random.randint(0, 10**6) for _ in range(979)]), 
     sorted([random.randint(0, 10**6) for _ in range(4236)]))
    ]

intermediate_ratio_suite = [
    # 1) Random values; n/m = 2
    (sorted([random.randint(0, 10**6) for _ in range(7500)]),
     sorted([random.randint(0, 10**6) for _ in range(15000)])),
    # 2) Random values; n/m = 1.5
    (sorted([random.randint(0, 10**6) for _ in range(2000)]),
     sorted([random.randint(0, 10**6) for _ in range(3000)])),
    # 3) Random values; n/m ≈ 4
    (sorted([random.randint(0, 10**6) for _ in range(2500)]),
     sorted([random.randint(0, 10**6) for _ in range(10000)])),
    # 4) Random values; n/m = 3.33
    (sorted([random.randint(0, 10**6) for _ in range(2718)]),
     sorted([random.randint(0, 10**6) for _ in range(9050)])),
    # 5) Random values; n/m = 1.75
    (sorted([random.randint(0, 10**6) for _ in range(4000)]),
     sorted([random.randint(0, 10**6) for _ in range(7000)])),
    # 6) Random values; n/m = 3.5
    (sorted([random.randint(0, 10**6) for _ in range(2000)]),
     sorted([random.randint(0, 10**6) for _ in range(7000)])),
]


def run_benchmark(M, N):
    m, n = len(M), len(N)
    benchmark_stats = [(m, n), n/m, IT_Bound(m, n)]
    correct_answer = sorted(M + N)
    for merging_algorithm in algorithms:
        merged, comparison_count = merging_algorithm(M[:], N[:])
        benchmark_stats.append((comparison_count, "CORRECT" if merged == correct_answer else "INCORRECT"))
    
    return benchmark_stats

def run_general_benchmarks():
    suite_stats = [["List lengths", "n/m", "IT_Bound"] + [algorithm.__name__ for algorithm in algorithms]]
    for benchmark in general_benchmark_suite:
        suite_stats.append(run_benchmark(*benchmark))
    return suite_stats

def run_intermediate_benchmarks():
    suite_stats = [["List lengths", "n/m", "IT_Bound"] + [algorithm.__name__ for algorithm in algorithms]]
    for benchmark in intermediate_ratio_suite:
        suite_stats.append(run_benchmark(*benchmark))
    return suite_stats