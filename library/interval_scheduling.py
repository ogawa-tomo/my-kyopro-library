class Interval:
    def __init__(self, left: int, right: int) -> None:
        self.left = left
        self.right = right


# 区間スケジューリング
def interval_scheduling(intervals: list[Interval]):
    intervals.sort(key=lambda i: i.right)

    count = 0
    prev: Interval | None = None
    for interval in intervals:
        if prev is None or prev.right < interval.left:
            prev = interval
            count += 1

    return count
