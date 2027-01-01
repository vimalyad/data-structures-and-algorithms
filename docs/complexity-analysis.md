# Complexity notes

[Problem index](problem-index.md) · [Practice archive](../leetcode/)

The bounds below describe specific methods in this repository. Auxiliary space includes recursive calls and excludes input storage.

| Implementation | Time | Auxiliary space | Why |
| --- | --- | --- | --- |
| [Factorial](../algorithms/recursion/factorial.java), find | O(n) | O(n) | Each call reduces n by one and retains one stack frame. |
| [Fibonacci](../algorithms/recursion/fibonacci.java), solve | O(2ⁿ) upper bound | O(n) | Two branches recompute overlapping terms. Only one root-to-leaf chain is active at a time. |
| [Binary search tree](../data-structures/binary-trees/binary_search_tree/search_in_binary_search_tree.java), find | O(h) | O(h) | Search follows one child at each level of a tree of height h. The separate print traversal visits all nodes. |
| [Trapping rain water](../leetcode/2026/03-march/trapping_rain_water.java), maxWater | O(n) | O(1) | One of two pointers advances on each iteration. Only the two running maxima and a few counters are needed. |
| [Sum of subarray minimums](../leetcode/2026/03-march/sum_of_subarray_minimums.java), sumSubMins | O(n) | O(n) | Each index enters and leaves the monotonic stack at most once per pass. The two boundary arrays each hold n entries. |

## Counting a minimum once

For the array `[2, 2]` the subarrays are the two singletons and the pair. Their minimums add up to 6. The stack solution uses different comparisons on the two passes so only one of the equal elements claims the pair. Using strict comparisons on both sides can assign the pair twice.

## What changes the bounds?

A balanced search tree has logarithmic height. Inserting sorted keys into an ordinary unbalanced tree can produce a chain, increasing search time and call stack depth to O(n). For Fibonacci, saving earlier terms avoids repeated calls. An iterative implementation can retain just the last two terms.

These are operation counts for the code as written. Java integer overflow can affect computed answers even when the complexity estimate remains valid.
