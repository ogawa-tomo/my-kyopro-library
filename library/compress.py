from typing import Callable


# 二分探索
def most_right_ok(min_i: int, max_i: int, is_ok: Callable[[int], bool]):
    ok = min_i - 1
    ng = max_i + 1
    while ng - ok > 1:
        mid = (ok + ng) // 2
        if is_ok(mid):
            ok = mid
        else:
            ng = mid
    if ok < min_i:
        return None
    return ok


# 二分探索
def most_left_ok(min_i: int, max_i: int, is_ok: Callable[[int], bool]):
    ok = max_i + 1
    ng = min_i - 1
    while ok - ng > 1:
        mid = (ok + ng) // 2
        if is_ok(mid):
            ok = mid
        else:
            ng = mid
    if ok > max_i:
        return None
    return ok


# 座標圧縮
class Compress:
    def __init__(self, org_list: list[int]) -> None:
        self.compressed = sorted(list(set(org_list)))
        self.length = len(self.compressed)
        self.rank_by_value: dict[int, int] = dict()
        for i in range(len(self.compressed)):
            v = self.compressed[i]
            self.rank_by_value[v] = i

    # i位の値
    def from_rank(self, i):
        return self.compressed[i]

    # vの順位
    def to_rank(self, v):
        return self.rank_by_value[v]

    # 値がx以上になる最小の順位
    def min_rank_gte(self, x: int):
        return most_left_ok(0, self.length - 1, lambda i: self.compressed[i] >= x)

    # 値がx以下になる最大の順位
    def max_rank_lte(self, x: int):
        return most_right_ok(0, self.length - 1, lambda i: self.compressed[i] <= x)
