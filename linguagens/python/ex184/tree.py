class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class BinarySearchTree:
    def __init__(self):
        self.root = None


    def insert(self, value):
        new_node = Node(value)

        if self.root is None:
            self.root = new_node
            return

        current = self.root   #current == atual

        while True:
            if value < current.value:
                if current.left is None:
                    current.left = new_node
                    return

                current = current.left

            elif value > current.value:

                if current.right is None:
                    current.right = new_node
                    return

                current = current.right

            else:
                return

    def search(self,value):
        current = self.root

        while current is not None:
            if value == current.value:
                return True

            elif value <= current.value:
                current = current.left

            else:
                current = current.right

        return False
        

bst = BinarySearchTree()

bst.insert(50)
bst.insert(30)
bst.insert(70)
bst.insert(20)

print(bst.search(40))
print(bst.search(60))