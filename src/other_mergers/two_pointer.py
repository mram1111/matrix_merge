def two_pointer(M:list, N:list) -> list:
    comparisons = 0

    answer = []
    while M and N:
        comparisons += 1
        if M[-1] >= N[-1]:
            answer.append(M.pop())
        else:
            answer.append(N.pop())
    
    return M + N + answer[::-1], comparisons