import os
import sys


def solve_one(U, masks):
    full = (1 << U) - 1
    union = 0
    for m in masks:
        union |= m
    if union != full:
        return -1
    # Dedupe, drop empty, drop dominated (subset of another) sets.
    uniq = [m for m in set(masks) if m]
    if full in uniq:
        return 1
    uniq.sort(key=int.bit_count, reverse=True)
    kept = []
    for m in uniq:
        for k in kept:
            if m | k == k:
                break
        else:
            kept.append(m)
    maxsize = kept[0].bit_count()

    # Element degrees; renumber so low-degree elements get low bits,
    # making the lowest uncovered bit the most constrained element.
    deg = [0] * U
    for m in kept:
        x = m
        while x:
            b = x & -x
            deg[b.bit_length() - 1] += 1
            x ^= b
    order = sorted(range(U), key=deg.__getitem__)
    newpos = [0] * U
    invdeg = [0.0] * U
    for rank, e in enumerate(order):
        newpos[e] = rank
        invdeg[rank] = 0.5 / deg[e]
    scored = []
    for m in kept:
        nm = 0
        sc = 0.0
        x = m
        while x:
            b = x & -x
            r = newpos[b.bit_length() - 1]
            nm |= 1 << r
            sc += invdeg[r]
            x ^= b
        scored.append((nm.bit_count() + sc, nm))
    scored.sort(reverse=True)
    sets = [s for _, s in scored]

    cover = [[] for _ in range(U)]
    neigh = [0] * U
    for s in sets:  # best-first: large sets covering rare elements first
        x = s
        while x:
            b = x & -x
            e = b.bit_length() - 1
            cover[e].append(s)
            neigh[e] |= s
            x ^= b
    cover_by_bit = {1 << e: cover[e] for e in range(U)}
    neigh_by_bit = {1 << e: neigh[e] for e in range(U)}

    # Lower bounds: size bound and two greedy packings (sets of elements
    # no two of which share a subset), low-degree elements first / last.
    lb = (U + maxsize - 1) // maxsize
    cnt = 0
    u = full
    while u:
        b = u & -u
        cnt += 1
        u &= ~neigh_by_bit[b]
    if cnt > lb:
        lb = cnt
    cnt = 0
    u = full
    while u:
        cnt += 1
        u &= ~neigh[u.bit_length() - 1]
    if cnt > lb:
        lb = cnt

    # Greedy upper bound.
    u = full
    ub = 0
    while u:
        best = max(sets, key=lambda s: (s & u).bit_count())
        u &= ~best
        ub += 1
    if lb >= ub:
        return ub

    failed = {}

    def dfs(u, r):
        if not u:
            return True
        pc = u.bit_count()
        if r == 0 or pc > r * maxsize:
            return False
        if failed.get(u, -1) >= r:
            return False
        # Packing bound, with early exit once it exceeds r.
        cnt = 0
        x = u
        while x:
            b = x & -x
            cnt += 1
            if cnt > r:
                failed[u] = r
                return False
            x &= ~neigh_by_bit[b]
        cands = cover_by_bit[u & -u]
        if r == 1:
            for s in cands:
                if s & u == u:
                    return True
            failed[u] = r
            return False
        if pc > 28:
            # Near the root, ordering branches by immediate gain pays off;
            # deeper down the static order is cheaper.
            cands = sorted(cands, key=lambda s: (s & u).bit_count(), reverse=True)
        for s in cands:
            if dfs(u & ~s, r - 1):
                return True
        failed[u] = r
        return False

    for k in range(lb, ub):
        if dfs(full, k):
            return k
    return ub


def main():
    data = None
    out_path = None
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    for name in names:
        if name.endswith(".in"):
            with open(os.path.join(in_dir, name), "rb") as f:
                data = f.read()
            out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
            out_path = os.path.join(out_dir, name[:-3] + ".out")
            break
    if data is None:
        data = sys.stdin.buffer.read()

    nums = list(map(int, data.split()))
    if not nums:
        return
    pow2 = [1 << e for e in range(40)]
    t = nums[0]
    i = 1
    out = []
    for _ in range(t):
        U = nums[i]
        M = nums[i + 1]
        i += 2
        masks = []
        for _ in range(M):
            k = nums[i]
            i += 1
            m = 0
            for e in nums[i:i + k]:
                m |= pow2[e]
            i += k
            masks.append(m)
        out.append(str(solve_one(U, masks)))
    text = "\n".join(out) + "\n"
    if out_path is not None:
        with open(out_path, "w") as f:
            f.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
