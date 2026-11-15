# Unit 5 Discussion: Search Algorithms

## Overview

This assignment compares linear search and binary search.

## Learning Objectives

- Implement linear search
- Implement binary search
- Compare performance
- Analyze algorithm efficiency

## Requirements

1. Test both algorithms on a small dataset.
2. Test both algorithms on a large dataset.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world search scenario.


## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Explain when to use linear versus binary search, including tradeoffs in real-world scenarios.

---------------------------
# Reflection

I learned how linear search and binary search work differently when searching through a list. Linear search checks each value one at a time until it finds the target or reaches the end of the list. Binary search requires a sorted list and repeatedly halves the remaining values based on comparisons to the midpoint. I implemented both algorithms and added iteration counters to compare their efficiency.

The hardest part was initially understanding how binary search determines which half of the list to search next. Once I understood how the midpoint and the low and high indexes worked together, the process was simple to understand. I also learned how to use Python's enumerate() function to simplify linear search.

Additionally, I learned that binary search has O(log n) time complexity compared to linear search's O(n). Testing larger datasets displayed how significant the difference can be. Linear search is useful for smaller or unsorted datasets, while binary search can be better for searching large, sorted datasets. Keeping that in mind, sorting the data takes additional work, and linear search can be faster anyway when the target is very close to the beginning. I think my parts inventory example showed how binary search could efficiently locate part numbers in a sorted inventory.