"""
=====================================================
UNIT 5 DISCUSSION: SEARCH ALGORITHMS (LINEAR vs BINARY)
=====================================================

INSTRUCTIONS:
In this assignment, you will implement and analyze two
fundamental search algorithms: linear search and binary search.

You will demonstrate your understanding by modifying the
provided code, running experiments on different dataset sizes,
and clearly explaining your results through code comments
and program output.
"""


def linear_search(lst, target):
    """
    TODO (Student):
    Implement a linear search algorithm.

    Requirements:
    - Search the list from beginning to end.
    - Return the index if the target is found.
    - Return -1 if the target is not found.
    - Add comments explaining why linear search
      has O(n) time complexity.
    """

    # Linear search has O(n) time complexity because it has to check
    # every item in the list until either the target is found, or
    # it figures out none of the items in the list is the target
    iterations = 0
    for index, item in enumerate(lst):
        iterations += 1

        if item == target:
            return index, iterations

    return -1, iterations


def binary_search(lst, target):
    """
    TODO (Student):
    Implement a binary search algorithm.

    Requirements:
    - Assume the list is already sorted.
    - Repeatedly reduce the search space by half.
    - Return the index if the target is found.
    - Return -1 if the target is not found.
    - Add comments explaining how each iteration
      reduces the search space.
    """
    # Each iteration reduces search space by comparing the target to the mid point
    # checking if the target is > or < than the midpoint, then cutting the list in half
    # based on where the target could be. It repeats this until the target is found or there's no
    # more left to search. The comparisons make it so that it doesn't need to check every single
    # value.
    low = 0
    high = len(lst) - 1
    iterations = 0

    while high >= low:
        iterations += 1
        mid = (low + high) // 2

        if lst[mid] == target:
            return mid, iterations
        elif lst[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1, iterations


# Helper method to display linear search results
def _linear_print(lst, target):
    index, iterations = linear_search(lst, target)
    if index != -1:
        return (f"linear_search(lst, target)"
                f"\n--> item found at index: {index}"
                f"\n--> iterations: {iterations}")

    return (f"linear_search(lst, target)"
                f"\n--> item not found (index = -1)"
                f"\n--> iterations: {iterations}")


# Helper method to display binary search results
def _binary_print(lst, target):
    index, iterations = binary_search(lst, target)
    if index != -1:
        return (f"binary_search(lst, target)"
                f"\n--> item found at index: {index}"
                f"\n--> iterations: {iterations}")

    return (f"binary_search(lst, target)"
            f"\n--> item not found (index = -1)"
            f"\n--> iterations: {iterations}")


# Method that displays variables and search results
def display_searches(lst, target):
    l_msg = _linear_print(lst, target)
    b_msg = _binary_print(lst, target)

    if len(lst) > 10:
        print_list = f"[{lst[0]}, {lst[1]}, {lst[2]}, . . ., {lst[-1]}]"
    else:
        print_list = lst

    print(f"lst = {print_list}"
          f"\ntarget = {target}"
          f"\n\n{l_msg}"
          f"\n\n{b_msg}")


def main():
    print("=== UNIT 5: SEARCH ALGORITHMS ===")

    # ===============================
    # TODO (Student): SMALL DATASET
    # ===============================
    #
    # Requirements:
    # 1. Create a small sorted dataset.
    # 2. Test both linear search and binary search.
    # 3. Search for:
    #    - a value that exists
    #    - a value that does not exist
    # 4. Use comments to clearly explain the results.

    print("\n=== SMALL DATASET TEST ===")
    print("TODO: Create a small dataset and test both searches.\n")

    lst = [10, 20, 30, 40, 50]

    print("= A value that exists =")
    target = 40
    display_searches(lst, target)
    # Expected output:
    # item found at index: 3
    # iterations: 4 (linear), 2 (binary)

    print("\n= A value that doesn't exist =")
    target = 45
    display_searches(lst, target)
    # Expected output:
    # item not found
    # iterations: 5 (linear), 3 (binary)


    # ===============================
    # TODO (Student): LARGE DATASET
    # ===============================
    #
    # Requirements:
    # 1. Create a much larger sorted dataset.
    # 2. Test both search algorithms.
    # 3. Compare the results.
    # 4. Use comments to explain why binary search becomes more
    #    efficient as datasets grow larger.

    print("\n=== LARGE DATASET TEST ===")
    print("TODO: Create a larger dataset and compare results.\n")

    lst = list(range(1000))
    target = 900

    display_searches(lst, target)
    # Expected output:
    # item found at index: 900
    # iterations: 901 (linear), 10 (binary)

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Single-element list
    # - Value not present
    # - Value at the first position
    # - Value at the last position
    #
    # Explain what happens in each case.

    print("\n==== EDGE CASE TESTS ====")
    print("TODO: Demonstrate and explain edge cases.\n")

    print("== Value not present ==")
    lst = list(range(1000))
    target = 1000

    display_searches(lst, target)
    # Expected output:
    # item not found
    # iterations: 1000 (linear), 10 (binary)

    # Linear search scans every number, 0 - 999 doesn't find a match, returns -1

    # Binary search compares the target to the midpoint, halves the list by whether the target is > or <,
    # repeats this process 10 times, returning -1 after not finding the target

    print("\n== Value in first position ==")
    target = 0

    display_searches(lst, target)
    # Expected output:
    # item found at index: 0
    # iterations: 1(linear), 9 (binary)

    # Since the list is sorted, linear search beats binary search in iterations here
    # Linear search finds it at index 0 instantly, while binary search jumps to the mid point, then halves
    # the list 9 times

    # ===============================
    # REAL WORLD SCENARIO
    # ===============================
    print("\n==== REAL WORLD SCENARIO ====")
    print("> Searching through a large inventory to see if a part number exists")
    print("> Numbers divisible by 100 are not included in the list")

    # List from 1 - 1000, excluding anything divisible by 100
    part_numbers = [i for i in range(1, 1001) if i % 100 != 0]

    test1 = 40
    test2 = 400

    print("\n== Test 1 ==")
    display_searches(part_numbers, test1)

    print("\n== Test 2 ==")
    display_searches(part_numbers, test2)

if __name__ == "__main__":
    main()