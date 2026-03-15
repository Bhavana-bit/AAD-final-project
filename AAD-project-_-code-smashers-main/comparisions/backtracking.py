import matplotlib.pyplot as plt
import colorsys
import math

def get_color_for_index(index):
    """
    Generate a distinct RGB color for a given integer index.

    Parameters:
        index (int): Unique index used to generate a hue.

    Returns:
        tuple: (r, g, b) color values in range [0,1].
    """
    hue = (index * 0.17) % 1.0
    r, g, b = colorsys.hsv_to_rgb(hue, 0.8, 0.9)
    return (r, g, b)


def draw_graph(nodes, edges, coloring=None, title="Graph"):
    """
    Draw a graph using Matplotlib.

    Parameters:
        nodes (list): List of node identifiers.
        edges (list): List of (u, v) edges.
        coloring (dict, optional): Node → color index mapping.
        title (str): Title of the plot.

    Notes:
        Nodes are placed on a circle. Colors are assigned using get_color_for_index().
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
        plt.plot(x, y, color="black")

    # Draw nodes
    for node in nodes:
        x, y = pos[node]
        if coloring and node in coloring:
            color = get_color_for_index(coloring[node])
        else:
            color = (1, 1, 1)

        plt.scatter(x, y, s=700, color=[color], edgecolors="black")
        plt.text(x, y, str(node), ha="center", va="center", fontsize=12)

    plt.title(title)
    plt.axis("off")
    plt.show()


def is_valid(node, color, adj, coloring):
    """
    Check if assigning a color to a node is valid.

    Parameters:
        node (int): Node being colored.
        color (int): Color index.
        adj (dict): Adjacency list.
        coloring (dict): Current node → color assignments.

    Returns:
        bool: True if no adjacent node has the same color.
    """
    for neighbor in adj[node]:
        if neighbor in coloring and coloring[neighbor] == color:
            return False
    return True


def backtrack_with_k_colors(nodes, adj, coloring, node_index, k):
    """
    Attempt to color the graph using exactly k colors via backtracking.

    Parameters:
        nodes (list): Ordering of nodes to color.
        adj (dict): Adjacency list.
        coloring (dict): Current partial coloring.
        node_index (int): Index of the node being processed.
        k (int): Number of colors allowed.

    Returns:
        bool: True if successful, False otherwise.
    """
    if node_index == len(nodes):
        return True

    node = nodes[node_index]

    for color in range(k):
        if is_valid(node, color, adj, coloring):
            coloring[node] = color
            if backtrack_with_k_colors(nodes, adj, coloring, node_index + 1, k):
                return True
            del coloring[node]  # backtrack

    return False


def backtracking_coloring(nodes, edges):
    """
    Compute a minimum graph coloring using optimal backtracking.

    Parameters:
        nodes (list): List of graph nodes.
        edges (list): List of edges as (u, v).

    Returns:
        dict: Node → color index mapping representing minimal coloring.
    """
    adj = {node: [] for node in nodes}
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    # Order nodes by decreasing degree to reduce backtracking
    nodes_sorted = sorted(nodes, key=lambda x: len(adj[x]), reverse=True)

    # Try increasing number of colors until success
    for k in range(1, len(nodes) + 1):
        coloring = {}
        if backtrack_with_k_colors(nodes_sorted, adj, coloring, 0, k):
            final_coloring = {node: coloring[node] for node in nodes}
            return final_coloring

    return {}


def load_graph(filename):
    """
    Load a graph from a file.

    File format:
        n m
        u1 v1
        u2 v2
        ...

    Parameters:
        filename (str): Path to graph file.

    Returns:
        tuple: (nodes_list, edges_list)
    """
    with open(filename) as f:
        n, m = map(int, f.readline().split())
        edges = []
        for _ in range(m):
            u, v = map(int, f.readline().split())
            edges.append((u, v))
    return list(range(n)), edges


# -------------------------
# MAIN EXECUTION
# -------------------------
if __name__ == "__main__":
    """
    Interactive entry point.
    Loads a graph file, performs optimal backtracking coloring,
    visualizes before and after, and prints final color assignment.
    """
    filename = input("Enter graph file (sparse.txt/random.txt/dense.txt): ")

    nodes, edges = load_graph(filename)

    draw_graph(nodes, edges, None, "Graph Before Coloring")

    coloring = backtracking_coloring(nodes, edges)

    draw_graph(nodes, edges, coloring, "Graph After Backtracking Coloring")

    print("\nFinal Coloring:")
    for node in sorted(coloring):
        print(f"Node {node}: Color {coloring[node]}")

    total_colors = max(coloring.values()) + 1
    print(f"\nTotal Minimum Colors Used: {total_colors}")