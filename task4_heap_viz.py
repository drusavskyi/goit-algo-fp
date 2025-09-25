import uuid
import heapq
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
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph

def draw_tree(tree_root: Node):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)
    colors = [d['color'] for _, d in tree.nodes(data=True)]
    labels = {n: d['label'] for n, d in tree.nodes(data=True)}
    plt.figure(figsize=(8,5))
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.show()

# ГОЛОВНЕ: формуємо дерево із масиву-купи
def array_to_heap_tree(arr) -> Node:
    """arr — масив як у heapq (мін-купа). Створюємо повне двійкове дерево."""
    nodes = [Node(v) for v in arr]
    for i in range(len(arr)):
        L, R = 2*i+1, 2*i+2
        if L < len(arr): nodes[i].left = nodes[L]
        if R < len(arr): nodes[i].right = nodes[R]
    return nodes[0]

if __name__ == "__main__":
    data = [7, 3, 10, 12, 5, 1, 9]
    heapq.heapify(data)          # будуємо мін-купу
    root = array_to_heap_tree(data)
    draw_tree(root)