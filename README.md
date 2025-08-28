This program introduces matrix_merge, a novel merging algorithm, and compares it to other known merging algorithms.

In short, matrix_merge conceptualizes a merge between two lists as finding the "correct" monotone path through a matrix.

    Call the two lists M and N, and their lengths m and n. Then, matrix_merge creates an (m + 1)*(n + 1) matrix, in which a down move (incrementing the current row) appends an element from M to the merged list and a right move (incrementing the current column) appends an element from N to the merged list.

    For instance, if M = [1, 3, 7, 9, 11] and N = [2, 4, 6, 8, 10], the correct down-right path (shown below) indicates the correct merged list [1, 2, 3, 4, 6, 7, 8, 9, 10, 11].

                | None |  02  |  04  |  07  |  08  |  10  |
        | None |  ↓↓  |      |      |      |      |      |
        |  01  |  →→  |  ↓↓  |      |      |      |      |
        |  03  |      |  →→  |  →→  |  ↓↓  |      |      |
        |  07  |      |      |      |  →→  |  ↓↓  |      |
        |  09  |      |      |      |      |  →→  |  ↓↓  |
        |  11  |      |      |      |      |      |Finish|          

At each stage in the merging process, matrix_merge determines which comparison will eliminate the most paths while preserving the most viable comparison points. This decision process is computed by dynamic programming across the merge matrix. 

Compared to the other algorithms tested, it requires fewer comparisons on inputs where the two lists lengths are not highly skewed or nearly equal.

It is meant purely as a theoretical exploration of the information theory involved in merging, NOT as a practical replacement for current merging algorithms.

For more information, read:
    docs/background.md
    docs/algorithm.md
    docs/benchmarks.md

Future updates:
    - Numerical approximation of path counts, as opposed to exact integer DP
    - Merging arbitrarily multiple lists at once, represented with a higher-dimension merge tensor