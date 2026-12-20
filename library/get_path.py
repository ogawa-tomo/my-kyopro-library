from collections import deque
import sys


sys.setrecursionlimit(10**9)  # 10^9が限界らしく、10^10にするとREになっちゃった


class Node:
    def __init__(self, i: int) -> None:
        self.i = i
        self.to_nodes: list[Node] = []
        self.distance: int | None = None  # スタートからの距離
        self.visited = False
        self.color = 0

    def __repr__(self) -> str:
        return str(self.i + 1)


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


class GetPath:
    def __init__(self, nodes: list[Node], start: Node, goal: Node) -> None:
        self.nodes = nodes
        self.start = start
        self.goal = goal
        self.path: list[Node] = []

    def dfs(self, node: Node):
        node.visited = True
        if node == self.goal:
            self.path.append(node)
            return True
        for to_node in node.to_nodes:
            if not to_node.visited and self.dfs(to_node):
                self.path.append(node)
                return True
        return False

    def get_path(self):
        if self.dfs(self.start):
            self.path.reverse()
            return self.path


def get_path(nodes: list[Node], start: Node, goal: Node):
    for node in nodes:
        node.visited = False
    gp = GetPath(nodes, start, goal)
    return gp.get_path()


# 木についての直径パスを求める
def get_diameter_path_for_tree(nodes: list[Node]):
    bfs(nodes[0])

    farthest_node = nodes[0]
    distance = 0
    for node in nodes:
        if node.distance is None:
            raise
        if node.distance > distance:
            farthest_node = node
            distance = node.distance

    for node in nodes:
        node.distance = None

    bfs(farthest_node)

    farthest_node2 = farthest_node
    distance = 0
    for node in nodes:
        if node.distance is None:
            raise
        if node.distance > distance:
            farthest_node2 = node
            distance = node.distance

    diameter_path = get_path(nodes, farthest_node, farthest_node2)
    return diameter_path
