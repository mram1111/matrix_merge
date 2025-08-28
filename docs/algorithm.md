INDEXING NOTE: In this section, I will index from 0 for the rows and columns of the merge matrix, but from 1 for the lists M and N. This (sort of confusing) indexing is necessary because reaching the point (i, j) in the matrix means that we have taken i elements from M and j elements from N, so the indexing for the lists should be based on element counts.

Visualizing comparisons:

    Each comparison between two elements of M and N precludes any combined order incompatible with that comparison. Visualized, this looks like eliminating a portion of the merge matrix. 
        For instance, take the earlier example M = [1, 3, 7, 9, 11] and N = [2, 4, 6, 8, 10]. M[3] = 7 > N[3] = 6. Any path that visits row 3 before visiting column 3 is therefore impossible, as such a path would imply that M[3] comes before N[3] in the combined list. Updating the merge matrix with this result, we get:

                   | None |  02  |  04  |  06  |  08  |  10  |
            | None |      |      |      |      |      |      |
            |  01  |      |      |      |      |      |      |
            |  03  |      |      |      |      |      |      |
            |  07  |  XX  |  XX  |  XX  |(3, 3)|      |      |
            |  09  |  XX  |  XX  |  XX  |      |      |      |
            |  11  |  XX  |  XX  |  XX  |      |      |Finish|

        Now, compare M[4] to N[5]. M[4] = 9 < N[5] = 10, ruling out any path that visits column 5 before visiting row 4. The merge matrix now looks like:
        
                   | None |  02  |  04  |  06  |  08  |  10  |
            | None |      |      |      |      |      |  XX  |
            |  01  |      |      |      |      |      |  XX  |
            |  03  |      |      |      |      |      |  XX  |
            |  07  |  XX  |  XX  |  XX  |      |      |  XX  |
            |  09  |  XX  |  XX  |  XX  |      |      |(4, 5)|
            |  11  |  XX  |  XX  |  XX  |      |      |Finish|

        Generalizing, M[i] >= N[j] rules out all paths directly to the left of (i, j), while M[i] < N[j] rules out all paths directly above (i, j). 
        In code, we would rule out:
            merge_matrix[i:, :j] if M[i] >= N[j]
            merge_matrix[:i, j:] if M[i] < N[j]

Judging comparison value:
    
    A comparison has two outcomes, so matrix_merge assumes each comparison leads to the worse outcome to avoid gambling on lucky guesses.

    An obvious metric for a comparison's value is the minimum number of paths it rules out. This metric serves fairly well, and it has the advantage of being computable through dynamic programming:

        Recall that a comparison between M[i] and N[j] either rules out all of the paths which pass directly above (i, j), or all of the paths that pass directly to the left of it. 
        Assume that these values are known for point (i, j); that U[i, j] is the number of paths directly above (i, j), and L[i, j] is the number of paths directly to the left of (i, j).

        Then, for the point (i + 1, j):
            L[i + 1, j] = L[i, j] - (# of paths which pass through (i, j) from the left)
            U[i + 1, j] = U[i, j] + (# of paths which pass through (i, j) from the left)

        And for the point (i, j + 1):
            L[i, j + 1] = L[i, j] + (# of paths which pass through (i, j) from above)
            U[i, j + 1] = U[i, j + 1] - (# of paths which pass through (i, j) from above)
    
    However, this metric fails to appreciate another priority: the shape of the resulting lattice. Consider the case when m = n. Then, every comparison point on the diagonal will perfectly halve the path count, as shown below.

        Each cell (i, j) in this table shows min(L[i, j], U[i, j]), or the number of paths the comparison M[i] vs. N[j] will rule out in the worst case.
        [  0   0   0   0   0   0]
        [  0 126  56  21   6   1]
        [  0  56 126  66  26   6]
        [  0  21  66 126  66  21]
        [  0   6  26  66 126  56]
        [  0   1   6  21  56 126]
        (10 choose 5) = 252, and every point (i, i) for 1 <= i <= 5 has a worst-case value of 252/2 = 126.
    
    This metric treats all points on the diagonal as equivalent, but they are not. (1, 1) and (5, 5) are the best comparisons because they will leave an wide rectangular window no matter the outcome, aligning with the two-pointer strategy. In contrast, a point like (3, 3) will leave a crooked L-shaped lattice, which introduces unneeded complexity and hurts performance later down the line.

    To counteract this, the comparison-scoring metric also accounts for the number of remaining points after a comparison, where leaving more points improves the score. This is because comparisons which leave more crooked lattice shapes tend to also eliminate more lattice points. In essence, a better comparison is one which eliminates more paths by deleting fewer points.

    The metric used by matrix_merge can be intepreted as the "density" of the lattice post-comparison: (# of paths remaining) / (# of points remaining). The lower this value, the better the comparison. It is computed in log-space to avoid integer overflow and to give comparisons that rule out 0 paths a cost of infinity.

Main loop:

    The main "find comparison, make comparison" loop repeats while there are more than one paths through the lattice.

    To find the best comparison, initialize a pointer at (0, 0). A comparison at this invalid point would eliminate 0 paths and 0 lattice points.
    Walk the pointer along a down-right path from (0, 0) to (m, n).
        At (i, j), calculate density(i + 1, j) and density(i, j + 1) using the DP formulas above.
            If density(i + 1, j) <= density(i, j + 1), increment the row index.
            Else, increment the column index.
    Once the pointer has completed its walk, make a comparison at the point with the lowest worse-case density.
    Based on the outcome of this comparison, update the merge matrix and the total path count, and repeat.

Time complexity:

    Frankly, the time complexity of this algorithm blows up as m and n grow. It must compute new DP values each comparison, giving it a time complexity of m*n per comparison and a space complexity of m*n over the entire process. 

    I counteracted this by implementing hybrid_merge, a recursive divide-and-conquer "helper" algorithm which only calls matrix_merge once the subproblems have fallen below a certain size threshold. This *technically* makes each matrix_merge call a constant-time operation ;).

    Given two lists M and N, hybrid_merge binary searches M (the smaller list) to find the space in each list where the median of the combined list would be inserted. For example, if M = [1, 8, 13] and N = [2, 4, 7, 12, 19], hybrid_merge would find that the median 7.5 belongs at:
        [1       (7.5)     8       13]                    — Index 1 in M
        [2       4         7       (7.5)     12      19]  — Index 3 in N
    It is therefore safe to recurse by merging the two lower halves, the two upper halves, and then concatenating.
    So, hybrid_merge(M, N) would return:
        hybrid_merge(M[:1], N[:3]) + hybrid_merge(M[1:], N[3:])