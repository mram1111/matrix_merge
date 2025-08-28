import random
from .matrix_merge.merge import matrix_merge

def hybrid_merge(M, N):
    if not (M and N): return M + N, 0
    if len(M)*len(N) < 400_000: return matrix_merge(M, N)
    if len(M) > len(N):
        M, N = N, M
    
    m, n = len(M), len(N)
    target_cut = (m + n) // 2
    lo, hi = 0, m - 1

    split_comparisons = 0
    while lo <= hi:

        M_mid = (lo + hi) // 2
        N_mid = target_cut - M_mid

        N_rightmost = N[N_mid - 1] if N_mid else float('-inf')
        M_leftmost = M[M_mid] if M_mid != m else float('inf')

        if N_rightmost != float('-inf') and M_leftmost != float('inf'):
            split_comparisons += 1

        if N_rightmost >= M_leftmost:
            lo = M_mid + 1
        else:
            hi = M_mid - 1
    
    M_cut, N_cut = lo, target_cut - lo
    left_half, left_comparisons = hybrid_merge(M[:M_cut], N[:N_cut])
    right_half, right_comparisons = hybrid_merge(M[M_cut:], N[N_cut:])

    return left_half + right_half, \
           left_comparisons + split_comparisons + right_comparisons
