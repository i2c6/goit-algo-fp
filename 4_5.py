import uuid
import networkx as nx
import matplotlib.pyplot as plt

class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())

def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            l = add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            r = add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def draw_tree(tree_root, title="Binary Tree"):
    if not tree_root:
        return
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    plt.title(title)
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.show()

def build_heap_tree(heap_list):
    if not heap_list:
        return None
    nodes = [Node(val) for val in heap_list]
    for i in range(len(nodes)):
        left_idx = 2 * i + 1
        right_idx = 2 * i + 2
        if left_idx < len(nodes):
            nodes[i].left = nodes[left_idx]
        if right_idx < len(nodes):
            nodes[i].right = nodes[right_idx]
    return nodes[0]


def generate_color(step, total_steps):
    ratio = step / max(1, total_steps - 1) if total_steps > 1 else 1
    r = int(18 + (200 - 18) * ratio)
    g = int(50 + (230 - 50) * ratio)
    b = int(100 + (255 - 100) * ratio)
    return f"#{r:02X}{g:02X}{b:02X}"


def bfs_visualize(root):
    if not root:
        return
    queue = [root]
    visited = []
    while queue:

        curr = queue.pop(0)
        visited.append(curr)
        if curr.left: queue.append(curr.left)
        if curr.right: queue.append(curr.right)

    for i, node in enumerate(visited):
        node.color = generate_color(i, len(visited))
    draw_tree(root, "BFS")


def dfs_visualize(root):
    if not root:
        return
    stack = [root]
    visited = []

    while stack:
        curr = stack.pop()
        visited.append(curr)
        if curr.right: stack.append(curr.right)
        if curr.left: stack.append(curr.left)

    for i, node in enumerate(visited):
        node.color = generate_color(i, len(visited))
    draw_tree(root, "DFS")


if __name__ == "__main__":
    heap_array = [0, 4, 1, 5, 10, 3]
    heap_root = build_heap_tree(heap_array)
    draw_tree(heap_root, "Binary Tree")

    bfs_visualize(heap_root)
    dfs_visualize(heap_root)
