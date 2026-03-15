import matplotlib.pyplot as plt
import colorsys
import math

def get_color_for_index(index):
    """
    Generate a visually distinct RGB color for a given index.

    Parameters:
        index (int): Numerical index used to produce a unique hue.

    Returns:
        tuple: (r, g, b) color values in the range [0, 1].
    """
    hue = (index * 0.17) % 1.0
    r, g, b = colorsys.hsv_to_rgb(hue, 0.8, 0.9)
    return (r, g, b)


def draw_graph(nodes, edges, coloring=None, title="Graph"):
    """
    Visualize a graph using matplotlib, placing nodes in a circular layout.

    Parameters:
        nodes (list): List of node identifiers.
        edges (list): List of edges represented as (u, v) pairs.
        coloring (dict, optional): Mapping of node → color index. If None, graph is uncolored.
        title (str): Title for the plot.

    Behavior:
        - Nodes arranged in a circle.
        - Edges drawn as straight lines.
        - If 'coloring' is provided, each node is colored using get_color_for_index().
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
        if coloring is not None:
            color = get_color_for_index(coloring[node])
        else:
            color = (1, 1, 1)  # white
        plt.scatter(x, y, s=700, color=[color], edgecolors='black', zorder=2)
        plt.text(x, y, str(node), ha='center', va='center', fontsize=12)

    plt.title(title)
    plt.axis('off')
    plt.show()


def greedy_coloring(nodes, edges):
    """
    Perform greedy graph coloring.

    Parameters:
        nodes (list): List of graph nodes.
        edges (list): List of (u, v) edges.

    Returns:
        dict: Mapping node → color index.

    Algorithm:
        - Nodes processed in given order.
        - Each node is assigned the smallest color not used by its neighbors.
        - Runs fast, but NOT optimal; color count depends on node ordering.
    """
    graph = {node: [] for node in nodes}
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)

    coloring = {}

    for node in nodes:
        used_colors = set(coloring[n] for n in graph[node] if n in coloring)
        color = 0
        while color in used_colors:
            color += 1
        coloring[node] = color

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
        filename (str): Path to the graph file.

    Returns:
        tuple:
            nodes (list): List of node IDs [0 .. n-1].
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
    Program entry point:
        - Loads graph from file
        - Draws graph before coloring
        - Applies greedy coloring
        - Draws colored graph
        - Prints final coloring and total colors used
    """
    filename = input("Enter graph file: ")

    nodes, edges = load_graph(filename)

    draw_graph(nodes, edges, None, "Graph Before Greedy Coloring")

    coloring = greedy_coloring(nodes, edges)

    draw_graph(nodes, edges, coloring, "Graph After Greedy Coloring")

    print("\nFinal Coloring:")
    for node in sorted(coloring):
        print(f"Node {node}: Color {coloring[node]}")

    print(f"\nTotal Colors Used: {max(coloring.values()) + 1}")