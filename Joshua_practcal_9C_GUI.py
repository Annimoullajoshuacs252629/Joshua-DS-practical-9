import tkinter as tk
from tkinter import messagebox
from collections import defaultdict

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

class VisualDFSGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("DFS Graph Visualizer")
        self.root.geometry("600x520")

        self.node_positions = {
            'A': (300, 60),
            'B': (180, 160),
            'C': (420, 160),
            'D': (100, 260),
            'E': (260, 260),
            'F': (480, 260)
        }

        self.setup_graph()
        self.create_widgets()
        self.draw_graph()

    def setup_graph(self):
        self.g = Graph()
        for v in ['A', 'B', 'C', 'D', 'E', 'F']:
            self.g.add_vertex(v)
        edges = [('A', 'B'), ('A', 'C'), ('B', 'D'), ('B', 'E'), ('C', 'F')]
        for u, v in edges:
            self.g.add_edge(u, v)

    def create_widgets(self):
        control_frame = tk.Frame(self.root, pady=10)
        control_frame.pack()

        tk.Label(control_frame, text="Start Node:", font=("Arial", 11)).pack(side=tk.LEFT, padx=5)
        self.start_entry = tk.Entry(control_frame, width=5, font=("Arial", 11))
        self.start_entry.pack(side=tk.LEFT, padx=5)
        self.start_entry.insert(0, "A")

        run_btn = tk.Button(
            control_frame, 
            text="Run DFS", 
            command=self.run_dfs, 
            bg="#9C27B0", 
            fg="white", 
            font=("Arial", 10, "bold")
        )
        run_btn.pack(side=tk.LEFT, padx=10)

        reset_btn = tk.Button(control_frame, text="Reset", command=self.draw_graph)
        reset_btn.pack(side=tk.LEFT, padx=5)

        self.canvas = tk.Canvas(self.root, bg="white", height=320)
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=15, pady=5)

        self.output_label = tk.Label(self.root, text="", font=("Arial", 10), fg="#333333")
        self.output_label.pack(pady=10)

    def draw_graph(self, dfs_tree=None, start_node=None):
        self.canvas.delete("all")
        
        dfs_edges = set()
        if dfs_tree:
            for parent, children in dfs_tree.items():
                for child in children:
                    dfs_edges.add((parent, child))
                    dfs_edges.add((child, parent))

        drawn_edges = set()
        for node, neighbors in self.g.graph.items():
            x1, y1 = self.node_positions[node]
            for neighbor in neighbors:
                if (neighbor, node) not in drawn_edges:
                    x2, y2 = self.node_positions[neighbor]
                    is_dfs_edge = (node, neighbor) in dfs_edges
                    color = "#E91E63" if is_dfs_edge else "#B0BEC5"
                    width = 3 if is_dfs_edge else 1.5
                    self.canvas.create_line(x1, y1, x2, y2, fill=color, width=width)
                    drawn_edges.add((node, neighbor))

        radius = 20
        for node, (x, y) in self.node_positions.items():
            if node == start_node:
                bg_color = "#FFEB3B"
            elif dfs_tree and node in dfs_tree:
                bg_color = "#8E24AA"
            else:
                bg_color = "#00BCD4"

            self.canvas.create_oval(
                x - radius, y - radius, x + radius, y + radius, 
                fill=bg_color, outline="black", width=2
            )
            self.canvas.create_text(
                x, y, 
                text=node, 
                fill="white" if bg_color != "#FFEB3B" else "black", 
                font=("Arial", 11, "bold")
            )

    def run_dfs(self):
        start = self.start_entry.get().strip().upper()
        if start not in self.g.graph:
            messagebox.showerror("Error", f"Node '{start}' does not exist in graph!")
            return
        dfs_result = self.g.dfs_tree(start)
        self.draw_graph(dfs_tree=dfs_result, start_node=start)
        tree_str = " | ".join([f"{node}: {children}" for node, children in dfs_result.items()])
        self.output_label.config(text=f"DFS Tree starting from '{start}':\n{tree_str}")

if __name__ == "__main__":
    root = tk.Tk()
    app = VisualDFSGUI(root)
    root.mainloop()
