from Binary_Tree import treeNode


class BST(treeNode):

    # add a node into the binary search tree
    def insert(self, value):
        if value < self.val:
            self.left = self.left.insert(value) if self.left else BST(value)
        elif value > self.val:
            self.right = self.right.insert(value) if self.right else BST(value)
        return self

    def find(self, value):
        if value == self.val:
            return True
        elif value < self.val:
            if self.left:
                return self.left.find(value)
            else:
                return False
        elif value > self.val:
            if self.right:
                return self.right.find(value)
            else:
                return False

    def remove(self, value):
        if value < self.val:
            if self.left:
                self.left = self.left.remove(value)
        elif value > self.val:
            if self.right:
                self.right = self.right.remove(value)
        else:
      
            if not self.left:
                return self.right

        
            if not self.right:
                return self.left

            successor = self.right
            while successor.left:
                successor = successor.left

            self.val = successor.val

            self.right = self.right.remove(successor.val)

        return self

                 