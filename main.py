class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def is_valid_bst(root):
    def check(node, min_value, max_value):
        if node is None:
            return True

        if node.value <= min_value or node.value >= max_value:
            return False

        return (
            check(node.left, min_value, node.value)
            and
            check(node.right, node.value, max_value)
        )

    return check(root, float('-inf'), float('inf'))

root = TreeNode(10)
root.left = TreeNode(5)
root.right = TreeNode(15)

print("Чи є дерево коректним BST:", is_valid_bst(root))
