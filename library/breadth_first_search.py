from collections import deque


class Node:
    def __init__(self) -> None:
        self.to_nodes: list[Node] = []
        self.distance: int | None = None  # スタートからの距離


# 幅優先探索
def bfs(start_node: Node):
    d: deque[Node] = deque()

    d.append(start_node)
    start_node.distance = 0
    while d:
        node = d.popleft()
        if node.distance is None:
            raise
        distance = node.distance
        for to_node in node.to_nodes:
            if to_node.distance is None:
                d.append(to_node)
                to_node.distance = distance + 1


# 多始点BFS
def multi_source_bfs(start_nodes: list[Node]):
    d: deque[Node] = deque()

    for node in start_nodes:
        d.append(node)
        node.distance = 0
    while d:
        node = d.popleft()
        if node.distance is None:
            raise
        distance = node.distance
        for to_node in node.to_nodes:
            if to_node.distance is None:
                d.append(to_node)
                to_node.distance = distance + 1
