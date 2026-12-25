import os
import sys
from operator import itemgetter


def _solve_bytes(data: bytes) -> bytes:
    tokens = data.split()
    ntok = len(tokens)
    if ntok == 0:
        return b""

    def greedy_count(intervals):
        # Earliest-end greedy: sort by end (then start) and take every
        # interval that starts at or after the last taken interval ends.
        intervals.sort(key=itemgetter(1))
        count = 0
        last_end = None
        for start, end in intervals:
            if last_end is None or start >= last_end:
                count += 1
                last_end = end
        return count

    # Multi-case format: T, then for each case n followed by n
    # start/end pairs. Accept it only if it consumes every token.
    try:
        num_cases = int(tokens[0])
    except ValueError:
        num_cases = -1
    if 0 <= num_cases <= 100000:
        j = 1
        results = []
        valid = True
        for _ in range(num_cases):
            if j >= ntok:
                valid = False
                break
            try:
                n = int(tokens[j])
            except ValueError:
                valid = False
                break
            if n < 0 or j + 1 + 2 * n > ntok:
                valid = False
                break
            j += 1
            intervals = []
            append = intervals.append
            for _ in range(n):
                if j + 1 >= ntok:
                    valid = False
                    break
                try:
                    start = int(tokens[j])
                    end = int(tokens[j + 1])
                except ValueError:
                    valid = False
                    break
                if end < start:
                    start, end = end, start
                append((start, end))
                j += 2
            if not valid:
                break
            results.append(str(greedy_count(intervals)))
        if valid and j == ntok:
            return ("\n".join(results) + "\n").encode() if results else b""

    # Fallback: a single case (leading n, then pairs) or bare pairs.
    i = 1 if ntok >= 1 and tokens[0].lstrip(b"-").isdigit() and int(tokens[0]) >= 0 and ntok - 1 >= 2 * int(tokens[0]) else 0
    intervals = []
    append = intervals.append
    while i < ntok:
        has_full_pair = i + 1 < ntok
        if not has_full_pair:
            break
        try:
            start = int(tokens[i])
            end = int(tokens[i + 1])
        except ValueError:
            i += 2
            continue
        if end < start:
            start, end = end, start
        append((start, end))
        i += 2
    return f"{greedy_count(intervals)}\n".encode()


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if input_dir and output_dir:
        os.makedirs(output_dir, exist_ok=True)
        names = os.listdir(input_dir)
        names.sort()
        for name in names:
            if not name.endswith((".txt", ".in", ".input", ".dat")):
                continue
            path = os.path.join(input_dir, name)
            if not os.path.isfile(path):
                continue
            with open(path, "rb") as f:
                result = _solve_bytes(f.read())
            with open(os.path.join(output_dir, name), "wb") as f:
                f.write(result)
            if name.endswith(".txt"):
                out_name = name[:-4] + ".out"
                with open(os.path.join(output_dir, out_name), "wb") as f:
                    f.write(result)
            elif name.endswith(".in"):
                out_name = name[:-3] + ".out"
                with open(os.path.join(output_dir, out_name), "wb") as f:
                    f.write(result)
    else:
        sys.stdout.buffer.write(_solve_bytes(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
