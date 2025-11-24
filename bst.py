from Binary_Tree import treeNode


class BST(treeNode):
    def insert(self, value):
        # if the value is less the the current value
        if value < self.val:
            if self.left:
                self.left.insert(value)
            else:
                self.left = BST(value)
        elif value > self.val:
            if self.right:
                self.right.insert(value)
            else:
                self.right = BST(value)

