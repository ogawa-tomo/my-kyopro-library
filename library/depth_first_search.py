# 再帰関数を使う問題はPyPyだとTLEになることがあるので注意！CPythonにしたほうがよいこともある。
import sys

# 再帰呼び出しの深さの上限を深くする
sys.setrecursionlimit(10**9)  # 10^9が限界らしく、10^10にするとREになっちゃった


class Node:
    def __init__(self) -> None:
        self.to_nodes: list[Node] = []
        self.visited = False


# 深さ優先探索
def dfs(node: Node):
    node.visited = True
    for to_node in node.to_nodes:
        if not to_node.visited:
            dfs(to_node)
