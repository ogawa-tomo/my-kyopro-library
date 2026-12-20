# ユークリッドの互除法により最大公約数を求める
def gcd(*args: int):
    def gcd_(a: int, b: int):
        if b == 0:
            return a
        return gcd_(b, a % b)

    g = 0
    for a in args:
        g = gcd_(g, a)

    return g
