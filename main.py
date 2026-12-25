import os
import sys

# Maximum number of non-overlapping intervals per batch: sort by end
# time and greedily take every interval whose start >= the end of the
# last taken one (touching intervals are compatible).


def _solve_bytes(data):
    tokens = data.split()
    answers = []
    i = 0
    ntok = len(tokens)
    if i >= ntok:
        return answers
    t = int(tokens[i])
    i += 1
    for _ in range(t):
        if i >= ntok:
            break
        n = int(tokens[i])
        i += 1
        intervals = []
        append = intervals.append
        for _ in range(n):
            if i + 1 >= ntok:
                break
            append((int(tokens[i + 1]), int(tokens[i])))
            i += 2
        # Invariant: picking the earliest-finishing compatible interval
        # leaves maximal room for the rest, so this greedy choice is optimal.
        intervals.sort()
        count = 0
        last_end = None
        for end, start in intervals:
            if last_end is None or start >= last_end:
                count += 1
                last_end = end
        answers.append(str(count))
    return answers


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isdir(in_dir):
        names = sorted(x for x in os.listdir(in_dir) if x.endswith(".in"))
        if names:
            for name in names:
                with open(os.path.join(in_dir, name), "rb") as fh:
                    data = fh.read()
                answers = _solve_bytes(data)
                os.makedirs(out_dir, exist_ok=True)
                with open(os.path.join(out_dir, name[:-3] + ".out"),
                          "w", encoding="utf-8") as fh:
                    fh.write("\n".join(answers) + "\n")
            return
    data = sys.stdin.buffer.read()
    sys.stdout.write("\n".join(_solve_bytes(data)) + "\n")


if __name__ == "__main__":
    main()
