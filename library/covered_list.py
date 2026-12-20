class Cover:
    def __init__(self, left: int, right: int):
        self.left = left
        self.right = right


# 累積和の応用
# 座標ごとに覆われている数のリストを返す
def get_covered_list(covers: list[Cover], length: int):
    # 出席者数の前日比
    x = [0] * (length + 1)
    for cover in covers:
        x[cover.left] += 1
        x[cover.right + 1] -= 1

    # 累積和
    covered_list: list[int] = []
    total = 0
    for i in range(length):
        total += x[i]
        covered_list.append(total)

    return covered_list
