"""
====================================================
UNIT 6 DISCUSSION: Python Dictionaries as Hash Tables
====================================================

INSTRUCTIONS:
In this activity, you will work with Python dictionaries
to simulate the behavior of a hash table.

You will modify the provided starter code to demonstrate
common operations and explain key concepts.

Follow all TODO prompts in the code and ensure your output
clearly communicates what your program is doing at each step.

----------------------------------------------------
"""


def main():
    print("=== UNIT 6: DICTIONARIES AS HASH TABLES ===")

    print("\n=== INSERT OPERATIONS ===")
    print("TODO: Create a dictionary and add multiple key-value pairs.")

    # ===============================
    # TODO (Student): CREATE A HASH TABLE
    # ===============================
    #
    # Requirements:
    # 1. Create an empty dictionary.
    # 2. Add at least 5 key-value pairs.
    # 3. Add comments explaining how a dictionary
    #    behaves like a hash table.
    # 4. Display the contents of the dictionary.

    # A dictionary behaves like a hash table by assigning key-value pairs
    # and using a hash function to find values based on their keys
    table = {}

    table[10] = "Apple"
    table[20] = "Banana"
    table[30] = "Carrot"
    table[40] = "Dates"
    table[50] = "Eggplant"

    print(f"\nDictionary Contents: {table}")

    # ===============================
    # TODO (Student): LOOKUP OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Retrieve at least two existing keys.
    # 2. Clearly display the lookup results.
    # 3. Add meaningful comments to explain how the lookup works.

    print("\n=== LOOKUP OPERATIONS ===")
    print("TODO: Demonstrate successful key lookups.")

    # table.get(key) returns the found value
    print("(Searched Key :: Found Value)")
    print(f"> 20 :: {table.get(20)}")
    print(f"> 30 :: {table.get(30)}")

    # ===============================
    # TODO (Student): UPDATE OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Update the value associated with an existing key.
    # 2. Display the dictionary before and after the update.
    # 3. Use comments to explain what happens when an existing key is assigned
    #    a new value.

    print("\n=== UPDATE OPERATIONS ===")
    print("TODO: Demonstrate updating an existing key.")

    # Assigning an existing key with a new value overwrites it
    print(f"\nDictionary Before: {table}\n")

    table[20] = "Blueberry"
    table[30] = "Cherry"
    print('> table[20] = "Blueberry"')
    print('> table[30] = "Cherry"')

    print(f"\nDictionary After: {table}")

    # ===============================
    # TODO (Student): DELETE OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Delete at least one key-value pair.
    # 2. Display the dictionary before and after deletion.
    # 3. Use comments to explain what happens when a key is removed.

    print("\n=== DELETE OPERATIONS ===")
    print("TODO: Demonstrate deleting a key-value pair.")

    print(f"\nDictionary Before: {table}\n")

    # .pop removes the key-value pair and returns the removed value
    # if key is not found it returns None
    print("> table.pop(40, None)")
    print(f"> Value Removed: {table.pop(40, None)}")

    print(f"\nDictionary After: {table}")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Lookup a missing key
    # - Delete a missing key safely
    # - Update a missing key
    # - Use an empty dictionary
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASES ===")
    print("TODO: Demonstrate and explain edge cases.")

    print(f"\nDictionary Contents: {table}\n")

    # .get finds that key 40 doesn't exist and returns None
    print("= Lookup a missing key =")
    print("(Searched Key :: Found Value)")
    print(f"> 40 :: {table.get(40)}")

    # .pop finds that key 40 doesn't exist and returns None
    print("\n= Delete a missing key =")
    print("> table.pop(40, None)")
    print(f"> Value Removed: {table.pop(40, None)}")

    # ===============================
    # TODO (Student): REAL WORLD SCENARIO
    # ===============================

    print("\n=== REAL WORLD SCENARIO ===\n")

    print("= Grocery Catalogue =")

    juice_aisle = {
        1: "Apple Juice",
        2: "Banana Juice",
        3: "Carrot Juice",
        4: "Grapefruit Juice"
    }

    print(f"Juice Aisle Items: {juice_aisle}")
    print("\n> The store is no longer stocking grapefruit juice, but is now adding Mixed Berry Juice")

    juice_aisle[4] = "Mixed Berry Juice"

    print('> juice_aisle[4] = "Mixed Berry Juice"')
    print(f"\nUpdated Juice Aisle Items: {juice_aisle}")

if __name__ == "__main__":
    main()