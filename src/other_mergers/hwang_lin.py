import random

def hwang_lin(M:list, N:list) -> list:
    comparisons = 0
    answer = []

    while M and N:
        if len(M) > len(N):
            M, N = N, M
        m, n = len(M), len(N)

        alpha = (n//m).bit_length() - 1
        x = n - (1 << alpha)

        comparisons += 1
        if M[m - 1] <= N[x]:
            while len(N) > x:
                answer.append(N.pop())
        else:
            lo, hi = x + 1, n - 1

            while lo <= hi:
                mid = (lo + hi) // 2
                comparisons += 1
                if N[mid] > M[m - 1]:
                    hi = mid - 1
                else:
                    lo = mid + 1

            while len(N) > lo:
                answer.append(N.pop())
            answer.append(M.pop())
    
    return M + N + answer[::-1], comparisons