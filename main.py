import os
import sys

INF = 10 ** 9


_bits_cache = {}


def _bits_table(m):
    # For every mask over m cities, the tuple of (city, bit) pairs it holds.
    # Built once per m and reused across graphs in the same file.
    # Each mask's list is filled by appending, never by copying, so the
    # build costs one append per set bit over all masks.
    tab = _bits_cache.get(m)
    if tab is not None:
        return tab
    size = 1 << m
    bits = [[] for _ in range(size)]
    for j in range(m):
        bit = 1 << j
        pair = (j, bit)
        step = bit << 1
        for base in range(0, size, step):
            for mask in range(base + bit, base + step):
                bits[mask].append(pair)
    tab = [tuple(b) for b in bits]
    _bits_cache[m] = tab
    return tab


def cheapest_tour(n, dist):
    # dist: n x n symmetric matrix, dist[i][i] == 0.
    # Returns the exact minimum round-trip cost starting at city 0,
    # visiting every other city exactly once and returning to city 0.
    if n == 3:
        return dist[0][1] + dist[1][2] + dist[2][0]
    m = n - 1  # cities 1..n-1 are renumbered 0..m-1
    d = [row[1:] for row in dist[1:]]  # d[k][j] = dist[k+1][j+1]
    d0 = dist[0][1:]  # d0[j] = dist[0][j+1]
    size = 1 << m
    full = size - 1
    bits = _bits_table(m)
    dp = [[INF] * m for _ in range(size)]
    for j in range(m):
        dp[1 << j][j] = d0[j]
    for mask in range(1, full):
        rb = bits[full ^ mask]
        if not rb:
            continue
        dprow = dp[mask]
        for k, _ in bits[mask]:
            base = dprow[k]
            dk = d[k]
            for j, bit in rb:
                nm = mask | bit
                v = base + dk[j]
                rown = dp[nm]
                if v < rown[j]:
                    rown[j] = v
    best = INF
    last = dp[full]
    for j in range(m):
        v = last[j] + d0[j]
        if v < best:
            best = v
    return best


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    in_path = None
    stem = None
    if os.path.isdir(in_dir):
        for name in os.listdir(in_dir):
            if name.endswith(".in"):
                in_path = os.path.join(in_dir, name)
                stem = name[:-3]
                break
    if in_path is None:
        data = sys.stdin.buffer.read().split()
        if not data:
            return
        nums = list(map(int, data))
        t = nums[0]
        idx = 1
        answers = []
        for _ in range(t):
            n = nums[idx]
            idx += 1
            dist = []
            for _ in range(n):
                dist.append(nums[idx:idx + n])
                idx += n
            answers.append(cheapest_tour(n, dist))
        sys.stdout.write("\n".join(map(str, answers)) + "\n")
        return
    with open(in_path, "rb") as fh:
        nums = list(map(int, fh.read().split()))
    t = nums[0]
    idx = 1
    answers = []
    for _ in range(t):
        n = nums[idx]
        idx += 1
        dist = []
        for _ in range(n):
            dist.append(nums[idx:idx + n])
            idx += n
        answers.append(cheapest_tour(n, dist))
    text = "\n".join(map(str, answers)) + "\n"
    if os.path.isdir(out_dir):
        with open(os.path.join(out_dir, stem + ".out"), "w") as fh:
            fh.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
