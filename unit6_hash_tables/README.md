# Unit 6 Discussion: Dictionaries as Hash Tables

## Overview

This assignment uses Python dictionaries to demonstrate hash table behavior.

## Learning Objectives

- Insert key-value pairs
- Retrieve values efficiently
- Update existing values
- Remove entries
- Understand hashing concepts

## Requirements

1. Create and populate a dictionary.
2. Demonstrate lookup operations.
3. Demonstrate update operations.
4. Demonstrate delete operations.
5. Test edge cases.
6. Create a real-world scenario.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Explain how hash tables behave, what collisions are, and how hash tables can improve efficiency.

---------------------------
# Reflection

I learned how Python dictionaries work as hash tables by storing key-value pairs. I practiced inserting, looking up, updating, and deleting entries from a dictionary. I also learned how to use Python's get() and pop() functions to handle situations where a key might not exist.

The hardest part was initially understanding the difference between keys and values, and how updating an existing key differs from inserting a new one. I used numbers and fruits/vegetables for my key-value pairs, but initially made the mistake of using the fruits as keys instead of values. This caused some confusion when I tried to look up and update entries using the numbers. After correcting the key-value assignments and testing the different operations, I had a better understanding of how dictionaries work.

Additionally, I learned that hash tables use hash functions to help determine where data is stored and retrieved. Collisions occur when different keys map to the same location, which can be handled using methods like chaining or open addressing. Hash tables are efficient because searching, inserting, and deleting generally have O(1) average time complexity. Compared to linear search's O(n), this makes hash tables useful when working with large amounts of data.