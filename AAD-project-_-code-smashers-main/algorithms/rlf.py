import matplotlib.pyplot as plt
import colorsys
import math

def get_color_for_index(index):
    """
    Generate a distinct RGB color for a given index using HSV rotation.

    Parameters:
        index (int): Numerical index used to produce a unique color.

    Returns:
        tuple: (r, g, b) values in range [0, 1].
    """
    hue = (index * 0.17) % 1.0
    r, g, b = colorsys.hsv_to_rgb(hue, 0.8, 0.9)
    return (r, g, b)


def draw_graph(nodes, edges, coloring=None, title="Graph"):
    """
    Draw a graph using a circular node layout.

    Parameters:
        nodes (list): List of node identifiers.
        edges (list): List of edges, each as (u, v).
        coloring (dict, optional): Node → color index mapping. If None, nodes appear white.
        title (str): Title displayed above the graph.

    Notes:
        - Nodes positioned equally around a circle.
        - Edges drawn as straight black lines.
        - Node colors generated via get_color_for_index().
    """
    plt.figure(figsize=(6, 6))
    pos = {}
    n = len(nodes)

    # Position nodes in a circle
    for i, node in enumerate(nodes):
        angle = 2 * math.pi * i / n
        pos[node] = (math.cos(angle), math.sin(angle))

    # Draw edges
    for u, v in edges:
        x = [pos[u][0], pos[v][0]]
        y = [pos[u][1], pos[v][1]]
        plt.plot(x, y, color='black')

    # Draw nodes
    for node in nodes:
        x, y = pos[node]
        if coloring:
            color = get_color_for_index(coloring[node])
        else:
            color = (1, 1, 1)
        plt.scatter(x, y, s=700, color=[color], edgecolors='black', zorder=2)
        plt.text(x, y, str(node), ha='center', va='center', fontsize=12)

    plt.title(title)
    plt.axis('off')
    plt.show()


def rlf_coloring(nodes, edges):
    """
    Apply the RLF (Recursive Largest First) graph coloring algorithm.

    Parameters:
        nodes (list): List of graph nodes.
        edges (list): List of (u, v) edges.

    Returns:
        dict: Mapping node → color index.

    Algorithm Summary:
        - Repeatedly build one color class at a time.
        - Start each color class with the uncolored vertex of highest degree.
        - Add other uncolored vertices that do not conflict with the current color class.
        - Repeat until all vertices are colored.

    Characteristics:
        - Typically produces fewer colors than simple greedy.
        - Useful for dense or moderately dense graphs.
    """
    # Build adjacency list
    graph = {node: set() for node in nodes}
    for u, v in edges:
        graph[u].add(v)
        graph[v].add(u)

    coloring = {}
    uncolored = set(nodes)
    color_index = 0

    while uncolored:
        # Start with highest-degree uncolored vertex
        start = max(uncolored, key=lambda x: len(graph[x]))
        current_color_set = {start}
        coloring[start] = color_index
        uncolored.remove(start)

        added = True
        while added:
            added = False
            # Find next node that has NO edges to the current color set
            candidate = None
            for node in list(uncolored):
                if all(nei not in current_color_set for nei in graph[node]):
                    candidate = node
                    break

            if candidate is not None:
                coloring[candidate] = color_index
                current_color_set.add(candidate)
                uncolored.remove(candidate)
                added = True

        color_index += 1

    return coloring


def load_graph(filename):
    """
    Load a graph from a text file.

    Expected file format:
        n m
        u1 v1
        u2 v2
        ...

    Parameters:
        filename (str): Path to the input graph file.

    Returns:
        tuple:
            nodes (list): List of nodes [0 .. n-1].
            edges (list): List of (u, v) edges.
    """
    with open(filename) as f:
        n, m = map(int, f.readline().split())
        edges = []
        for _ in range(m):
            u, v = map(int, f.readline().split())
            edges.append((u, v))
    return list(range(n)), edges


if __name__ == "__main__":
    """
    Main program workflow:
        - Load graph file
        - Display uncolored graph
        - Run RLF coloring
        - Display colored graph
        - Print final color assignments
    """
    filename = input("Enter graph file: ")

    nodes, edges = load_graph(filename)

    draw_graph(nodes, edges, None, "Graph Before Coloring")

    coloring = rlf_coloring(nodes, edges)

    draw_graph(nodes, edges, coloring, "Graph After RLF Coloring")

    print("\nFinal Coloring:")
    for node in sorted(coloring):
        print(f"Node {node}: Color {coloring[node]}")

    print(f"\nTotal Colors Used: {max(coloring.values()) + 1}")