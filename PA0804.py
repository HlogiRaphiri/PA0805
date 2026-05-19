# PA0805 - Add two to n: n = n+ 2 or n += 2

def climb_stairs(N, stairs):
    steps = [1, 2, 3]
    memo = {}

    def dp(remaining, prev):
        if remaining == 0:
            return []
        if (remaining, prev) in memo:
            return memo[(remaining, prev)]

        for step in steps:
            if step != prev and step <= remaining:
                result = dp(remaining - step, step)
                if result is not None:
                    memo[(remaining, prev)] = [step] + result
                    return memo[(remaining, prev)]

        memo[(remaining, prev)] = None
        return None

    # Try starting moves
    for first in steps:
        if first != N and first <= stairs:
            result = dp(stairs - first, first)
            if result is not None:
                return [first] + result

    return []

print(climb_stairs(0, 5))