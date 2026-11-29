# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compares Bubble Sort and Merge Sort.

## Learning Objectives

- Implement Bubble Sort
- Implement Merge Sort
- Understand divide-and-conquer
- Compare algorithm efficiency

## Requirements

1. Test Bubble Sort and Merge Sort.
2. Use multiple datasets.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world sorting example.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare and contrast each sorting algorithm based on efficiency differences, tradeoffs made, and when to each.

---------------------------
# Reflection

I learned how to sort using bubble and merge methods. Bubble Sort compares elements that are next to each other, and swaps them when they are out of order, while Merge Sort uses recursion to divide a list into smaller halves before merging them back together in sorted order.

The hardest part of this assignment was understanding how recursion works in Merge Sort. I didn't understand how the individual lists were already sorted when passed into the merge function. I initially made the mistake of overthinking about impossible scenarios, like what if you had left = [1, 2] and right = [8, 4]. If this could happen, merge would create [1, 2, 8, 4] but this couldn't happen because at some point in the recursion we would have [8] and [4] and right should be [4, 8]. So, after walking through each recursive call and following how the values were returned and merged, I understood how smaller sorted lists eventually become one complete sorted list.

Bubble Sort was easier for me to understand and implement, but in cases where the list is reversed, we have O(n²) time complexity which makes it inefficient for larger datasets. Merge Sort is more complicated to implement, but its O(n log n) time complexity makes it more efficient for larger datasets.