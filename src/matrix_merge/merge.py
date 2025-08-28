import math
from .dp import DP

def matrix_merge(M:list, N:list) -> list:

    m, n = len(M), len(N)
    dp = DP(m, n)
    remaining_paths = dp.paths_to(m, n)
    remaining_points = (m + 1)*(n + 1)
    comparisons = 0
    
    while remaining_paths > 1:

        dp.new_comparison(remaining_paths, remaining_points)
        comparison_point, path_counts, point_counts = dp.find_comparison()

        comparisons += 1
        x, y = comparison_point
        if M[x - 1] >= N[y - 1]:
            dp.M_greater(x, y)
            remaining_paths -= path_counts[0]
            remaining_points = point_counts[0]
        else:
            dp.N_greater(x, y)
            remaining_paths -= path_counts[1]
            remaining_points = point_counts[1]
        dp.clear_merge_matrix(x, y)
    
    x, y = 0, 0
    answer = []
    while True:
        if x < m and dp.paths_to(x + 1, y) != 0:
            answer.append(M[x])
            x += 1
        elif y < n and dp.paths_to(x, y + 1) != 0:
            answer.append(N[y])
            y += 1
        else:
            return answer, comparisons