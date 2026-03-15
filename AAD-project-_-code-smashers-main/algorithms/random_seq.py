import matplotlib.pyplot as plt
import colorsys
import math
import random

def get_color_for_index(index):
    """
    Generate a distinct RGB color for a given integer index using HSV hue rotation.

    Parameters:
        index (int): Unique index used to generate a hue.

    Returns:
        tuple: (r, g, b) values between 0 and 1.
    """
    hue = (index * 0.17) % 1.0
    r, g, b = colorsys.hsv_to_rgb(hue, 0.8, 0.9)
    return (r, g, b)


def draw_graph(nodes, edges, coloring=None, title="Graph"):
    """
    Visualize a graph using a circular layout.

    Parameters:
        nodes (list): List of node identifiers.
        edges (list): List of (u, v) tuples representing edges.
        coloring (dict, optional): Mapping node → color index. If None, nodes appear white.
        title (str): Title displayed on the plot.

    Notes:
        - Nodes are placed equally around a circle.
        - Edges are straight black lines.
        - Colors generated via get_color_for_index().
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


def random_sequential_coloring(nodes, edges):
    """
    Color a graph using the Random Sequential Coloring algorithm.

    Parameters:
        nodes (list): List of graph nodes.
        edges (list): List of (u, v) edges.

    Returns:
        dict: Mapping node → assigned color index.

    Algorithm:
        - Node order is randomized.
        - Each node gets the smallest color not used by its already-colored neighbors.
        - Simple, fast heuristic but not optimal.
    """
    graph = {node: set() for node in nodes}
    for u, v in edges:
        graph[u].add(v)
        graph[v].add(u)

    # Randomize coloring order
    order = nodes.copy()
    random.shuffle(order)

    coloring = {}

    for node in order:
        used = {coloring[n] for n in graph[node] if n in coloring}
        color = 0
        while color in used:
            color += 1
        coloring[node] = color

    return coloring


def load_graph(filename):
    """
    Load a graph from a text file.

    Expected format:
        n m
        u1 v1
        u2 v2
        ...

    Parameters:
        filename (str): File path.

    Returns:
        tuple:
            nodes (list): Node IDs [0..n-1].
            edges (list): List of (u, v) pairs.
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
    Program entry point:
    - Loads graph file
    - Draws original graph
    - Applies Random Sequential Coloring
    - Draws colored graph
    - Prints final color assignments and number of colors used
    """
    filename = input("Enter graph file: ")

    nodes, edges = load_graph(filename)

    draw_graph(nodes, edges, None, "Graph Before Coloring")

    coloring = random_sequential_coloring(nodes, edges)

    draw_graph(nodes, edges, coloring, "Graph After Random Sequential Coloring")

    print("\nFinal Coloring:")
    for node in sorted(coloring):
        print(f"Node {node}: Color {coloring[node]}")

    print(f"\nTotal Colors Used: {max(coloring.values()) + 1}")