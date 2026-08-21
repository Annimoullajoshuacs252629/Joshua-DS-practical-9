from collections import defaultdict
import matplotlib.pyplot as plt
import networkx as nx

class Graph:
    def __init__(self):
        self.graph = defaultdict(list)

    def add_vertex(self, vertex):
        if vertex not in self.graph:
            self.graph[vertex] = []

    def add_edge(self, vertex1, vertex2):
        if vertex1 in self.graph and vertex2 in self.graph:
            self.graph[vertex1].append(vertex2)
            self.graph[vertex2].append(vertex1)

    def dfs_tree(self, start):
        """Perform DFS and return the Depth-First Tree as a dictionary."""
        visited = set()
        dfs_tree = defaultdict(list)

        def dfs(v):
            visited.add(v)
            for neighbor in self.graph[v]:
                if neighbor not in visited:
                    dfs_tree[v].append(neighbor)
                    dfs(neighbor)

        dfs(start)
        return dfs_tree

    def display(self):
        for vertex, edges in self.graph.items():
            print(f"{vertex}: {edges}")

    def visualize(self, dfs_tree=None):
        """Visualize the graph and optionally the DFS tree."""
        G = nx.Graph(self.graph)
        pos = nx.spring_layout(G)
        plt.figure(figsize=(12, 6))
        
        plt.subplot(121)
        nx.draw(
            G,
            pos,
            with_labels=True,
            node_color="lightblue",
            edge_color="gray",
            node_size=1000,
            font_size=15,
            font_weight="bold",
        )
        plt.title("Original Graph")

        if dfs_tree:
            T = nx.DiGraph(dfs_tree)
            plt.subplot(122)
            nx.draw(
                T,
                pos,
                with_labels=True,
                node_color="lightgreen",
                edge_color="red",
                node_size=1000,
                font_size=15,
                font_weight="bold",
                arrows=True,
            )
            plt.title("Depth-First Tree")

        plt.tight_layout()
        plt.show()

if __name__ == "__main__":
    g = Graph()
    for v in ["A", "B", "C", "D", "E", "F"]:
        g.add_vertex(v)

    g.add_edge("A", "B")
    g.add_edge("A", "C")
    g.add_edge("B", "D")
    g.add_edge("B", "E")
    g.add_edge("C", "F")

    print("Graph Adjacency List:")
    g.display()

    start_vertex = "A"
    tree = g.dfs_tree(start_vertex)
    print(f"\nDFS Tree starting from '{start_vertex}':")
    for vertex, children in tree.items():
        print(f"{vertex} -> {children}")

    g.visualize(dfs_tree=tree)
