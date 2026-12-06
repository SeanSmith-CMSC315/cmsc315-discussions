"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """

    # BFS processes nodes level by level
    # DFS processes through an entire branch first, then backtracks to go through unvisited branches

    # Errorhandling
    if start not in graph:
        return []

    queue = deque([start])      # A queue is used to maintain FIFO
    visited = {start}           # A set here is more efficient than lists in checking existence of items in it
    order = []                  # Used a list to maintain the appended order

    while queue:
        # Remove the first item in the queue
        # Append it to order[], in the order it was popped
        node = queue.popleft()
        order.append(node)

        # Neighbors are added to the queue to so they can be queued for later processing,
        # eventually processing all connected nodes
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order


# Custom function to display graphs legibly
def display(graph):
    print("\n== GRAPH ==")

    for node, connection in graph.items():
        print(f"{node}: {connection}")

    print("===========")


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    print("\n=== GRAPH STRUCTURE ===")
    print("TODO: Create and display a graph.")

    # These nodes could represent train stations
    # The edges would be the railroads that connect them
    graph = {
        "A": ["D", "E"],
        "B": ["C"],
        "C": ["B", "D", "F"],
        "D": ["A", "C"],
        "E": ["A"],
        "F": ["C"]
    }

    display(graph)

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")
    print("TODO: Perform and explain BFS traversal.")

    # BFS reads the graph dictionary, adding connecting nodes to the queue to be processed later
    # Since it's a queue, nodes are processed in FIFO order
    # A set stores visited nodes so they aren't re-processed
    order = bfs(graph, "A")
    print(f'\n> order = bfs(graph, "A")'
          f"\nTraversal Order: {order}")

    graph["G"] = ["D"]
    graph["D"].append("G")

    print('\n> graph["G"] = ["D"]'
          '\n> graph["D"].append("G")')

    display(graph)

    order = bfs(graph, "A")
    print(f"New Traversal Order: {order}")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    # Nothing different happens here. Just starts from a different node
    print("\n== Start from a different node ==")
    order = bfs(graph, "B")

    print('> order = bfs(graph, "B")'
          f"\nTraversal Order: {order}")

    # Since the graph is empty, an empty list is returned by the errorhandling
    print("\n== Empty Graph ==")
    empty_graph = {}
    display(empty_graph)

    order = bfs(empty_graph, "A")
    print('> order = bfs(empty_graph, "A")'
          f'\nTraversal Order: {order}')

    # ===============================
    # TODO (Student): REAL WORLD SCENARIO
    # ===============================
    print("\n=== REAL WORLD SCENARIO ===")
    print("\nEach node represents a coworker"
          "\nEach edge means that the coworker has the other coworker's phone number")

    phone_list = {
        "Crystal": ["Richard", "Tammy"],
        "Davis": ["Sean", "Tom"],
        "Richard": ["Sean", "Tom"],
        "Sean": ["Davis", "Richard", "Tammy"],
        "Tammy": ["Crystal", "Sean", "Toby"],
        "Toby": ["Tammy"],
        "Tom": ["Davis", "Richard"]
    }

    display(phone_list)

    order = bfs(phone_list, "Sean")

    print('> order = bfs(phone_list, "Sean")'
          f"\nTraversal Order: {order}")


if __name__ == "__main__":
    main()