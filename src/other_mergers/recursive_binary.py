def recursive_binary(M:list, N:list) -> list:
    comparisons = 0

    def search(M_bounds, N_bounds):
        nonlocal comparisons, M, N

        M_min, M_max = M_bounds
        N_min, N_max = N_bounds

        if M_max < M_min or N_max < N_min:
            return N[N_min:N_max + 1] + M[M_min:M_max + 1]
        
        M_mid = (M_min + M_max) // 2
        N_lo, N_hi = N_min, N_max

        while N_lo <= N_hi:
            comparisons += 1
            N_mid = (N_lo + N_hi) // 2
            if M[M_mid] >= N[N_mid]:
                N_lo = N_mid + 1
            else:
                N_hi = N_mid - 1
        
        return search((M_min, M_mid - 1), (N_min, N_lo - 1)) + [M[M_mid]] + search((M_mid + 1, M_max), (N_lo, N_max))

    return search((0, len(M) - 1), (0, len(N) - 1)), comparisons