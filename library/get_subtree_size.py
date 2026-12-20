import sys

sys.setrecursionlimit(10**9)  # 10^9が限界らしく、10^10にするとREになっちゃった


class Node:
    def __init__(self) -> None:
        self.to_nodes: list[Node] = []
        self.parent: Node | None = None
        self.subtree_size = 1
        self.x = 0


class Link:
    def __init__(self, i: int, left: Node, right: Node) -> None:
        self.i = i
        self.left = left
        self.right = right


# 部分木のサイズを調べる
# parentとsubtree_sizeの調査
def get_subtree_size(node: Node):
    subtree_size = 1
    for to_node in node.to_nodes:
        if to_node != node.parent:
            to_node.parent = node
            subtree_size += get_subtree_size(to_node)
    node.subtree_size = subtree_size
    return subtree_size
