import uuid, collections
import networkx as nx
import matplotlib.pyplot as plt

class Node:
    def __init__(self, key):
        self.left = None; self.right = None
        self.val = key; self.id = str(uuid.uuid4())

def add_edges(graph, node, pos, x=0, y=0, layer=1, color="skyblue"):
    if node:
        graph.add_node(node.id, color=color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, l, y-1, layer+1, color)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, r, y-1, layer+1, color)

def draw(tree_root, colors_map):
    G = nx.DiGraph(); pos = {tree_root.id: (0,0)}
    add_edges(G, tree_root, pos)
    labels = {n: d.get('label') for n, d in G.nodes(data=True)}
    colors = [colors_map.get(n, "#89CFF0") for n in G.nodes()]
    plt.figure(figsize=(9,5))
    nx.draw(G, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.show()

def gradient_hex(i, n):
    # темний->світліший відтінок (червонуватий)
    t = int(32 + (200-32) * (i/(max(1,n-1))))
    return f"#{t:02x}2a2a"

def bfs_colors(root):
    order = []; q = collections.deque([root]); seen=set([root.id])
    while q:
        u = q.popleft(); order.append(u.id)
        for v in (u.left, u.right):
            if v and v.id not in seen:
                seen.add(v.id); q.append(v)
    return {nid: gradient_hex(i, len(order)) for i, nid in enumerate(order)}

def dfs_colors(root):
    order = []; st = [root]; seen=set()
    while st:
        u = st.pop()
        if u.id in seen: 
            continue
        seen.add(u.id); order.append(u.id)
        # стек: спочатку правий, щоб лівий обробився першим (preorder)
        if u.right: st.append(u.right)
        if u.left:  st.append(u.left)
    return {nid: gradient_hex(i, len(order)) for i, nid in enumerate(order)}

if __name__ == "__main__":
    # приклад дерева
    root = Node(0)
    root.left = Node(4); root.left.left = Node(5); root.left.right = Node(10)
    root.right = Node(1); root.right.left = Node(3)

    draw(root, bfs_colors(root))  # візуалізація BFS
    draw(root, dfs_colors(root))  # візуалізація DFS (стек)