"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""


def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.
    """

    lst2 = lst.copy()
    max_i = len(lst2) - 1

    # Repeat through the list for each element
    for already_sorted in range(max_i):
        i = 0

        # While within an unsorted range
        while i < max_i - already_sorted:
            current = lst2[i]
            next = lst2[i + 1]

            # Swap values if current > next
            # Sorts by ascending order
            if current > next:
                lst2[i] = next
                lst2[i + 1] = current

            i += 1

    return lst2


def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.
    """

    # Return split lists into their recursive call
    if len(lst) <= 1:
        return lst

    # Split the list into left and right
    # Sort each half recursively
    mid = len(lst) // 2
    left = merge_sort(lst[:mid])
    right = merge_sort(lst[mid:])

    # Merge sorted halves, return combined sorted list
    return merge(left, right)


def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """

    sorted = []
    left_i = 0
    right_i = 0

    # Merge elements until a list runs out
    while left_i < len(left) and right_i < len(right):

        # Sort in ascending order
        if left[left_i] < right[right_i]:
            sorted.append(left[left_i])
            left_i += 1
        else:
            sorted.append(right[right_i])
            right_i += 1

    # Add remaining values to the end
    # One of these won't add anything because all values were added in the above while loop
    sorted.extend(left[left_i:])
    sorted.extend(right[right_i:])

    return sorted


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    print("TODO: Create an unsorted dataset and test both sorting algorithms.")
    unosrted = [2, 9, 1, 3, 4, 8, 6, 7, 5]

    print(f"\nUnosrted: {unosrted}")
    print(f"Bubble Sort: {bubble_sort(unosrted)}")
    print(f"Merge Sort: {merge_sort(unosrted)}")


    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    print("TODO: Create a second dataset and compare sorting results.")

    unosrted2 = ["Banana", "Apple", "Date", "Blueberry", "Hazelnut", "Grapes", "Eggplant", "Carrot", "Fig"]

    print(f"\nUnsorted: {unosrted2}")
    print(f"Bubble Sort: {bubble_sort(unosrted2)}")
    print(f"Merge Sort: {merge_sort(unosrted2)}")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    empty = []
    print(f"\nEmpty List:                     []"
          f"\nSorting an empty list (bubble): {bubble_sort(empty)}"
          f"\nSorting an empty list (merge):  {merge_sort(empty)}"
          f"\n> Bubble sort skips the loop after trying to iterate range(-1) times, returning the empty list"
          f"\n> Merge sort returns the empty list since len(empty) is already <= 1")

    reverse = [9, 8, 7, 6, 5, 4, 3, 2, 1]
    print(f"\nReverse List:                           [9, 8, 7, 6, 5, 4, 3, 2, 1]"
          f"\nSorting a reverse sorted list (bubble): {bubble_sort(reverse)}"
          f"\nSorting a reverse sorted list (merge):  {merge_sort(reverse)}"
          f"\n> Bubble sort swaps each value repeatedly until it's in the correct spot (this is a worst case, O(n^2))"
          f"\n> Merge sort divides the list into smaller halves and sorts recursively")

    # ===============================
    # TODO (Student): REAL WORLD SCENARIO
    # ===============================

    print("\n\n=== Employee Management: Sorting Active Employees ===")
    employees = ["Anna", "Susan", "Bill", "Jerry", "Randy", "Cecelia", "Dana"]

    print(f"Employee List:                       {employees}"
          f"\nSorting employees using bubble sort: {bubble_sort(employees)}"
          f"\nSorting employees using merge sort:  {merge_sort(employees)}")


if __name__ == "__main__":
    main()