import networkx as nx
import matplotlib.pyplot as plt

class treeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


    def compute_positions(self,node, x=0, y=0, pos=None, depth=0):
        if pos is None:
            pos = {}

        pos[node.val] = (x, y)

        # Horizontal offset shrinks as depth increases
        offset = 2 ** (3 - depth)   # tweak this number to adjust spread

        # Force horizontal spacing even if only one child exists
        if node.left:
            self.compute_positions(node.left, x - offset, y - 1, pos, depth + 1)

        if node.right:
            self.compute_positions(node.right, x + offset, y - 1, pos, depth + 1)

        return pos


    def draw_tree(self):
        root = self 
        G = nx.DiGraph()

        def add_edges(n):
            if n.left:
                G.add_edge(n.val, n.left.val)
                add_edges(n.left)
            if n.right:
                G.add_edge(n.val, n.right.val)
                add_edges(n.right)

        add_edges(root)

        pos = self.compute_positions(root)

        plt.figure(figsize=(7, 7))
        nx.draw(
            G,
            pos,
            with_labels=True,
            arrows=False,
            node_size=1200,
            node_color="lightblue",
            font_size=14
        )
        plt.show()

