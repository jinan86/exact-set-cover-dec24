import os
import sys


def solve_instance(universe_size, masks):
    full = (1 << universe_size) - 1
    union = 0
    for mask in masks:
        union |= mask
    if union != full:
        return -1
    if full == 0:
        return 0

    # Keep only maximal sets: a set contained in another is never needed
    # in a minimum cover.  Largest first so subsets drop out cheaply.
    masks = sorted(set(masks), key=int.bit_count, reverse=True)
    maximal = []
    for mask in masks:
        if mask == 0:
            continue
        for kept in maximal:
            if mask & ~kept == 0:
                break
        else:
            maximal.append(mask)
    masks = maximal
    if masks[0] == full:
        return 1

    # Renumber elements by increasing frequency.  Afterwards the lowest
    # uncovered element is a rarest one (good branching choice), and a
    # greedy packing that always takes the lowest remaining element
    # tends to be large (good lower bound).
    frequency = [0] * universe_size
    for mask in masks:
        rest = mask
        while rest:
            low = rest & -rest
            frequency[low.bit_length() - 1] += 1
            rest ^= low
    order = sorted(range(universe_size), key=frequency.__getitem__)
    remap = [0] * universe_size
    for new, old in enumerate(order):
        remap[old] = new
    renumbered = []
    for mask in masks:
        new_mask = 0
        rest = mask
        while rest:
            low = rest & -rest
            new_mask |= 1 << remap[low.bit_length() - 1]
            rest ^= low
        renumbered.append(new_mask)
    masks = renumbered

    # prefix[k] = most elements k sets could possibly cover.
    prefix = [0]
    for size in sorted((m.bit_count() for m in masks), reverse=True):
        prefix.append(prefix[-1] + size)

    # Sets covering each element (largest first), and for each element
    # the mask of elements sharing a set with it.
    covering = [[] for _ in range(universe_size)]
    conflict = [0] * universe_size
    for mask in masks:
        rest = mask
        while rest:
            low = rest & -rest
            element = low.bit_length() - 1
            covering[element].append(mask)
            conflict[element] |= mask
            rest ^= low
    for lst in covering:
        lst.sort(key=int.bit_count, reverse=True)

    # Greedy cover: an upper bound on the optimum.
    uncovered = full
    upper = 0
    while uncovered:
        best_gain = 0
        best_mask = 0
        for mask in masks:
            gain = (mask & uncovered).bit_count()
            if gain > best_gain:
                best_gain = gain
                best_mask = mask
        uncovered &= ~best_mask
        upper += 1

    # Lower bounds: set sizes, and a packing (elements no two of which
    # share a set each need their own set in any cover).
    lower = 1
    while prefix[lower] < universe_size:
        lower += 1
    packed = 0
    rest = full
    while rest:
        low = rest & -rest
        packed += 1
        rest &= ~conflict[low.bit_length() - 1]
    if packed > lower:
        lower = packed
    if lower >= upper:
        return upper

    # Branch and bound from above: depth-first search for a cover
    # smaller than the best known, branching on the lowest (rarest)
    # uncovered element.  A node is pruned when the size bound or the
    # packing bound on its uncovered elements exceeds the sets left,
    # or when the same uncovered mask was already reached no deeper.
    best = [upper]
    seen = {}

    def search(uncovered, depth, bits):
        if uncovered == 0:
            if depth < best[0]:
                best[0] = depth
            return
        remaining = best[0] - 1 - depth
        if remaining < 0 or prefix[remaining] < bits:
            return
        packed = 0
        rest = uncovered
        while rest:
            low = rest & -rest
            packed += 1
            if packed > remaining:
                return
            rest &= ~conflict[low.bit_length() - 1]
        previous = seen.get(uncovered)
        if previous is not None and previous <= depth:
            return
        seen[uncovered] = depth
        element = (uncovered & -uncovered).bit_length() - 1
        next_depth = depth + 1
        for mask in covering[element]:
            child = uncovered & ~mask
            search(child, next_depth, child.bit_count())
            if best[0] == lower:
                return

    search(full, 0, universe_size)
    return best[0]


def solve(data):
    numbers = list(map(int, data.split()))
    if not numbers:
        return b""
    pos = 1
    answers = []
    for _ in range(numbers[0]):
        universe_size = numbers[pos]
        subset_count = numbers[pos + 1]
        pos += 2
        masks = []
        for _ in range(subset_count):
            count = numbers[pos]
            pos += 1
            mask = 0
            for element in numbers[pos:pos + count]:
                mask |= 1 << element
            pos += count
            masks.append(mask)
        answers.append(str(solve_instance(universe_size, masks)))
    return ("\n".join(answers) + "\n").encode()


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        names = [name for name in os.listdir(input_dir) if name.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, name[:-3] + ".out"), "wb") as handle:
            handle.write(solve(data))
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
