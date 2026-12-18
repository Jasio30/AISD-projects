import math

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class Tree:
    def __init__(self):
        self.root = None


def insert_bst(root, value): 
    if root is None:
        return Node(value)
    
    if value < root.value:
        root.left = insert_bst(root.left, value)
    elif value > root.value:
        root.right = insert_bst(root.right, value)
    return root

def build_avl_from_sorted(values):
    if not values:
        return None
    
    mid = len(values) // 2
    root = Node(values[mid])
    
    root.left = build_avl_from_sorted(values[:mid])
    root.right = build_avl_from_sorted(values[mid+1:])
    
    return root

def find_min(root):
    current = root
    while current and current.left is not None:
        current = current.left
    return current.value if current else None

def find_max(root):
    current = root
    while current and current.right is not None:
        current = current.right
    return current.value if current else None

def find_min_max(root):
    return find_min(root), find_max(root)



def inorder(root, result):
    if root:
        inorder(root.left, result)
        result.append(root.value)
        inorder(root.right, result)
    return result

def preorder(root, result):
    if root:
        result.append(root.value)
        preorder(root.left, result)
        preorder(root.right, result)
    return result

def postorder(root, result):
    if root:
        postorder(root.left, result)
        postorder(root.right, result)
        result.append(root.value)
    return result



def remove(root, value):
    if root is None:
        return None
        
    if value < root.value:
        root.left = remove(root.left, value)
    elif value > root.value:
        root.right = remove(root.right, value)
    else:
        if root.left is None:
            return root.right
        elif root.right is None:
            return root.left
            
        min_right = find_min(root.right)
        root.value = min_right
        root.right = remove(root.right, min_right)
        
    return root

def delete_all(root):
    if root:
        delete_all(root.left)
        delete_all(root.right)
        print(f"Deleting: {root.value}")

def right_rotate(parent, node):

    left_child = node.left
    node.left = left_child.right

    left_child.right = node
    parent.right = left_child
    
    return left_child

def left_rotate(parent, node):

    right_child = node.right
    node.right = right_child.left

    right_child.left = node
    parent.right = right_child

    return right_child

def dsw_rebalance(tree):
    if tree.root is None:
        return

    dummy = Node(0)
    dummy.right = tree.root
    
    n = 0
    current = dummy
    while current.right is not None:
        if current.right.left is not None:
            right_rotate(current, current.right)
        else:
            current = current.right
            n += 1
            
    m = 2 ** int(math.log2(n + 1)) - 1
    
    def compress(dummy_root, count):
        curr = dummy_root
        for _ in range(count):
            if curr.right is None: break
            left_rotate(curr, curr.right)
            curr = curr.right
            
    compress(dummy, n - m)
    while m > 1:
        m //= 2
        compress(dummy, m)
        
    tree.root = dummy.right

def export_tikz(node):
    if not node:
        return "Brak drzewa"
        
    if node.left or node.right:
        l_str = f"child {{ {export_tikz(node.left)} }}" if node.left else "child[missing] {}"
        r_str = f"child {{ {export_tikz(node.right)} }}" if node.right else "child[missing] {}"
        return f"node {{{node.value}}}\n  {l_str}\n  {r_str}"
    else:
        return f"node {{{node.value}}}"