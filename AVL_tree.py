from bst import BST
import networkx as nx
import matplotlib.pyplot as plt

class AVL(BST):
    def __init__(self, val=0, left=None, right=None):
        super().__init__(val, left, right)
        self.height = 1

    
    def calc_height(self,node):
        return node.height if node else 0
    
    # calculates the balance factor (left subtree height minus right subtree height)
    def calc_balance(self):
        return self.calc_height(self.left) - self.calc_height(self.right)
    
    def insert(self, value):
        if value < self.val:
            self.left = self.left.insert(value) if self.left else AVL(value)
        elif value > self.val:
            self.right = self.right.insert(value) if self.right else AVL(value)

        self.height = max(self.calc_height(self.left), self.calc_height(self.right)) + 1
        return self  

            
    def remove(self, value):
        if value < self.val:
            if self.left:
                self.left = self.left.remove(value)

        elif value > self.val:
            if self.right:
                self.right = self.right.remove(value)

        else:
            # node found

            if not self.left:
                return self.right

            if not self.right:
                return self.left

            # replace with successor
            successor = self.right
            while successor.left:
                successor = successor.left

            self.val = successor.val
            self.right = self.right.remove(successor.val)


        self.height = max(self.calc_height(self.left),self.calc_height(self.right)) + 1

        return self
    
    def draw_tree_height(self):
        root = self
        G = nx.DiGraph()

        # Collect all nodes for labeling
        nodes = []

        def add_edges(n):
            nodes.append(n)
            if n.left:
                G.add_edge(n.val, n.left.val)
                add_edges(n.left)
            if n.right:
                G.add_edge(n.val, n.right.val)
                add_edges(n.right)

        add_edges(root)

        # Label nodes with value and height
        labels = {n.val: f"{n.val}\n(h={n.height})" for n in nodes}

        pos = self.compute_positions(root)

        plt.figure(figsize=(7, 7))
        nx.draw(
            G,
            pos,
            labels=labels,       
            arrows=False,
            node_size=1400,
            node_color="lightblue",
            font_size=12
        )
        plt.show()

    def draw_tree_Bal(self):
        root = self
        G = nx.DiGraph()

        # Collect all nodes for labeling
        nodes = []

        def add_edges(n):
            nodes.append(n)
            if n.left:
                G.add_edge(n.val, n.left.val)
                add_edges(n.left)
            if n.right:
                G.add_edge(n.val, n.right.val)
                add_edges(n.right)

        add_edges(root)

        # Label nodes with value and height
        labels = {n.val: f"{n.val}\n(b={n.calc_balance()})" for n in nodes}

        pos = self.compute_positions(root)

        plt.figure(figsize=(7, 7))
        nx.draw(
            G,
            pos,
            labels=labels,       
            arrows=False,
            node_size=1400,
            node_color="lightblue",
            font_size=12
        )
        plt.show()


        