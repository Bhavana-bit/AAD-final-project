import random

# ---------------------------------------------------------
# Generate a random graph
# ---------------------------------------------------------
def generate_graph(n, edge_prob=0.3):
    """
    Generate an undirected random graph using Erdős–Rényi model.

    Parameters:
        n (int): Number of nodes.
        edge_prob (float): Probability of creating an edge between any two nodes.

    Returns:
        list: List of edges as (u, v) pairs.
    """
    edges = []
    for u in range(n):
        for v in range(u + 1, n):
            if random.random() < edge_prob:
                edges.append((u, v))
    return edges


# ---------------------------------------------------------
# Build adjacency list
# ---------------------------------------------------------
def build_adj(n, edges):
    """
    Build an adjacency list representation of a graph.

    Parameters:
        n (int): Number of nodes.
        edges (list): List of edges (u, v).

    Returns:
        dict: Mapping node → list of neighbors.
    """
    adj = {i: [] for i in range(n)}
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    return adj


# ---------------------------------------------------------
# Fitness = number of conflicts
# ---------------------------------------------------------
def fitness(chrom, adj):
    """
    Compute the number of color conflicts in a chromosome.

    Parameters:
        chrom (list): List where chrom[u] = assigned color of node u.
        adj (dict): Adjacency list.

    Returns:
        int: Number of conflicting edges (same color on adjacent nodes).
    """
    conflicts = 0
    for u in adj:
        for v in adj[u]:
            if chrom[u] == chrom[v]:
                conflicts += 1
    return conflicts


# ---------------------------------------------------------
# Crossover
# ---------------------------------------------------------
def crossover(p1, p2):
    """
    Perform one-point crossover between two parent chromosomes.

    Parameters:
        p1 (list): Parent 1 chromosome.
        p2 (list): Parent 2 chromosome.

    Returns:
        list: Child chromosome created by mixing segments of p1 and p2.
    """
    point = random.randint(1, len(p1) - 1)
    return p1[:point] + p2[point:]


# ---------------------------------------------------------
# Mutation
# ---------------------------------------------------------
def mutate(chrom, k):
    """
    Mutate a chromosome by changing the color of a random node.

    Parameters:
        chrom (list): Chromosome to mutate.
        k (int): Number of possible colors.

    Returns:
        None: The chromosome is modified in-place.
    """
    idx = random.randint(0, len(chrom) - 1)
    chrom[idx] = random.randint(0, k - 1)


# ---------------------------------------------------------
# Genetic Algorithm for Graph Coloring
# ---------------------------------------------------------
def GA_color_graph(n, edges, k=4, pop_size=40, generations=200):
    """
    Apply a Genetic Algorithm to approximately color a graph.

    Parameters:
        n (int): Number of nodes.
        edges (list): List of (u, v) edges.
        k (int): Number of allowed colors.
        pop_size (int): Number of chromosomes in the population.
        generations (int): Number of iterations to evolve.

    Returns:
        tuple:
            best_chromosome (list): Best coloring found.
            best_fitness (int): Number of conflicts in best solution.

    Algorithm Details:
        - Population initialized with random colorings.
        - Fitness = number of color conflicts.
        - Elitism: best 5 carried over.
        - Parents chosen from top 20.
        - Crossover + mutation evolves population.
        - Stops early if a valid coloring is found.
    """
    adj = build_adj(n, edges)

    # Initial population
    population = [[random.randint(0, k - 1) for _ in range(n)] for _ in range(pop_size)]

    for gen in range(generations):

        # Sort by fitness
        population.sort(key=lambda c: fitness(c, adj))

        # Perfect coloring found
        if fitness(population[0], adj) == 0:
            return population[0], 0

        # New population with elitism
        new_pop = population[:5]

        while len(new_pop) < pop_size:
            p1 = random.choice(population[:20])
            p2 = random.choice(population[:20])
            child = crossover(p1, p2)

            if random.random() < 0.2:
                mutate(child, k)

            new_pop.append(child)

        population = new_pop

    # Return best if perfect coloring not found
    return population[0], fitness(population[0], adj)


# ---------------------------------------------------------
# RUN SIMPLE EXAMPLE
# ---------------------------------------------------------
n = 12
edges = generate_graph(n, 0.3)

coloring, conflicts = GA_color_graph(n, edges, k=4)

print("Edges:", edges)
print("Coloring:", coloring)
print("Conflicts:", conflicts)