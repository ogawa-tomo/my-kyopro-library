class Cover2D:
    def __init__(self, min_i: int, min_j: int, max_i: int, max_j: int):
        self.min_i = min_i
        self.min_j = min_j
        self.max_i = max_i
        self.max_j = max_j


# 2次元累積和の応用
# 座標ごとに覆われている数を返す
def get_covered_2d_list(covers: list[Cover2D], H: int, W: int):
    # (i, j)における差分
    x: list[list[int]] = []
    for _ in range(H + 1):
        x.append([0] * (W + 1))
    for cover in covers:
        x[cover.min_i][cover.min_j] += 1
        x[cover.min_i][cover.max_j + 1] -= 1
        x[cover.max_i + 1][cover.min_j] -= 1
        x[cover.max_i + 1][cover.max_j + 1] += 1

    # 累積和を求める
    covered_2d_list: list[list[int]] = []
    for _ in range(H):
        covered_2d_list.append([0] * W)
    for i in range(H):
        for j in range(W):
            if j == 0:
                covered_2d_list[i][j] = x[i][j]
                continue
            covered_2d_list[i][j] = covered_2d_list[i][j - 1] + x[i][j]
    for j in range(W):
        for i in range(H):
            if i == 0:
                continue
            covered_2d_list[i][j] = covered_2d_list[i - 1][j] + covered_2d_list[i][j]

    return covered_2d_list
