Information-Theoretic Bound:

    Given two ordered lists M and N (again with lengths m and n), there are (m+n choose m) = (m+n choose n) potential combined orders. This can be seen either directly or through the path-finding analogy.

        Directly, a combined order is determined by which m out of the total m + n spaces should be filled with the elements of M; afterwards, element placement is fixed by the existing orders of M and N.

        Visually, a combined order is a monotone path from (0, 0) to (m, n). There are (m + n)Choose(m) such paths because, of the m + n total steps that must be made, a path is determined by choosing which m of them is a downward step.
    
    Comparison-based merging can be defined as the process of narrowing down the potential orderings from (m+n choose m) to 1 by ruling out orderings through comparisons.

    Each comparison (i, j) between M[i] and N[j] has two mutually exclusive outcomes: either M[i] >= N[j] or M[i] < N[j]. This tells us that:
        (# of remaining orderings s.t. M[i] >= N[j]) + (# of remaining orderings s.t. M[i] < N[j]) = (# of remaining orderings)
    A merging algorithm can therefore, at best, hope to halve the number of remaining orderings with each comparison. If a comparison eliminates more than half of the search space, the other outcome would have eliminated less than half, and we cannot assume the luckier outcome.

    This leads us to our best possible performance of a merging algorithm. Assuming that every comparison reduces the search space by a half, we get a bound of log2(m + n choose m).
    This bound becomes more useful after applying Stirling's approximation: log2(x!) = x*log2(x) - x*log2(e).

        log2(m + n choose m) 
        = log2((m + n)!/(m!n!)) 
        = log2((m + n)!) - log2(m!) - log2(n!). Through Stirling's approximation:
        ≈ ((m + n)log2(m + n) - (m + n)log2(e)) - (m*log2(m) - m*log2(e)) - (n*log2(n) - n*log2(e)) 
        = m*log2(m + n) + n*log2(m + n) - m*log2(m) - n*log2(n) 
        = (m*log2(m + n) - m*log2(m)) + (n*log2(m + n) - n*log2(n))
         +—————————————————————————————————+
        =|m*log2(1 + n/m) + n*log2(1 + m/n)|
         +—————————————————————————————————+

List Length Ratios:

    The best merging strategy depends on the ratio between lengths of the lists. 
    Assuming WLOG m <= n, there are essentially two poles for their ratio. Each of these poles has a clear optimal strategy:
        1. n/m = n, or m = 1.
            The optimal strategy for this pole is binary insertion of the single M element into N. Each step compares this lone M element to the middle element of the current N section. If M's element >= N[mid], then repeat on the greater half of the current N section; if N[mid] is greater, repeat on the lower half of the current N section.
            This takes log2(n + 1) comparisons, which we also get by plugging in m = 1 into our above bound:
                The first term, m*log2(1 + n/m) becomes log2(n + 1).
                The second term, n*log2(1 + m/n) tends toward zero. m/n → 0 and therefore the log argument tends towards 1.
        2. n/m = 1, or m = n.
            The optimal strategy here is the standard two-pointer merging algorithm. At each step, compare the first element of M to the first element of N. Append the lower of the two to the growing merged list, and remove this element from the list it came from. Repeat until one of the lists becomes empty.
            This takes m + n - 1 comparisons, which again coheres with the bound:
                Since m/n = 1, m*log2(1 + n/m) = m*log2(2) = m, and n*log2(1 + m/n) = n*log2(2) = n.
    
    An optimal merging algorithm must accomodate both poles, as well as all of the intermediate ratios.

Existing Algorithms:

    As mentioned above, binary insertion and the two-pointer merge both achieve optimality at a single pole of the n/m ratio. 

    Two-pointer merge:
        Discussed above.
    
    Binary Insertion:
        Discussed above, although I implemented a recursive version.
        This version first binary-inserts the middle element of M (the shorter list) into N. If that element belongs at index i in N, the algorithm then finds:
            left_half = merge(M[:mid], N[:i])
            right_half = merge(M[mid + 1:], N[i:])
        It then returns M[mid] sandwiched between the two halves:
            left_half + [M[mid]] + right_half

    Hwang-Lin:
        The best known algorithm blending the behavior of binary insertion and the two-pointer merge.

        Main loop:
            Call a the greatest power of 2 <= n/m. Compare M[0] to N[a - 1]. 
                If M[0] >= N[a - 1]: Pop N[:a] from N and append it to the merged list. Pop M[0] from M and append it to the merged list.
                If M[0] < N[a - 1]: Binary insert M[0] into N[:a - 1]. Pop all elements of N <= M[0] and append them to the merged list. Pop M[0] and append it to the merged list.
            Redefine m and n after these removals. Repeat until one of the lists is empty.
    
        Optimality at both poles:
            m = 1: 
                a is the greatest power of 2 <= n. If M[0] >= N[a - 1], then over half of the list was eliminated. This is better than binary search. If M[0] < N[a - 1], then the remaining list is one less than a power of two, so the subsequent binary insertion requires exactly log2(a) comparisons. log(a) <= log(n), so including the first comparison, this process required log2(n) + 1 comparisons.
        
            m = n: 
                a = 1, so Hwang-Lin will compare M[0] to N[0]. This mimics the two-pointer merge, and its behavior will only diverge from the two-pointer merge if the updated ratios indicate a new strategy.
    
    Essentially, the algorithm-to-beat is Hwang-Lin. While it cannot be beaten at either pole, it does deviate from the bound when n/m is neither particularly large nor small. In these intermediate ratios, the optimal strategy is much less clear. 
        
