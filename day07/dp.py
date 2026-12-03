import random
import time
import matplotlib.pyplot as plt

def fib_naive(n: int) -> int:
    if n <= 1:
        return n
    return fib_naive(n - 1) + fib_naive(n - 2)

def fib_memo(n: int, memo: dict[int, int] | None = None) -> int:
    if memo is None:
        memo = {}
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]

def knapsack_dp(values: list[int], weights: list[int], cap: int) -> tuple[int, list[int]]:
    """Return (best_value, chosen_item_indices) for 0/1 Knapsack."""
    n = len(values)
    knapsack = [[0] * (cap + 1) for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        for w in range(cap + 1):
            if weights[i - 1] <= w:
                knapsack[i][w] = max(knapsack[i - 1][w], knapsack[i - 1][w - weights[i - 1]] + values[i - 1])
            else:
                knapsack[i][w] = knapsack[i - 1][w]

    best_value = knapsack[n][cap]
    chosen_items = []
    w = cap
    for i in range(n, 0, -1):
        if knapsack[i][w] != knapsack[i - 1][w]:
            chosen_items.append(i - 1)
            w -= weights[i - 1]
    chosen_items.reverse()
    return best_value, chosen_items

def knapsack_bruteforce(values: list[int], weights: list[int], cap: int) -> int:
    """Exact O(2^n) solver for verification on small instances (n <= 15)."""
    n = len(values)
    best_value = 0
    def backtrack(i: int, current_value: int, current_weight: int) -> None:
        nonlocal best_value
        if i == n:
            if current_weight <= cap:
                best_value = max(best_value, current_value)
            return
        backtrack(i + 1, current_value, current_weight)
        backtrack(i + 1, current_value + values[i], current_weight + weights[i])

    backtrack(0, 0, 0)
    return best_value

def benchmark_fib() -> None:
    print("=== Fibonacci Benchmark (n = 30..35) ===")
    for n in range(30, 36):
        t0 = time.perf_counter()
        res_naive = fib_naive(n)
        t_naive = time.perf_counter() - t0

        t0 = time.perf_counter()
        res_memo = fib_memo(n)
        t_memo = time.perf_counter() - t0

        assert res_naive == res_memo, f"Mismatch at n={n}: {res_naive} != {res_memo}"
        print(
            f"n={n} | val={res_memo:<8} | "
            f"naive={t_naive:.5f}s | memo={t_memo:.7f}s"
        )


def verify_knapsack(num_trials: int = 20) -> None:
    print(f"\n=== Verifying knapsack_dp vs Brute Force ({num_trials} trials, n <= 15) ===")
    rng = random.Random(42)

    for trial in range(1, num_trials + 1):
        n = rng.randint(1, 15)
        values = [rng.randint(1, 100) for _ in range(n)]
        weights = [rng.randint(1, 50) for _ in range(n)]
        cap = rng.randint(1, sum(weights))

        bf_val = knapsack_bruteforce(values, weights, cap)
        dp_val, chosen = knapsack_dp(values, weights, cap)

        assert dp_val == bf_val, f"Trial {trial} failed: dp={dp_val} != bf={bf_val}"
        assert sum(weights[i] for i in chosen) <= cap, f"Trial {trial} exceeded capacity!"
        assert sum(values[i] for i in chosen) == dp_val, f"Trial {trial} item values don't match!"

    print(f"All {num_trials} random instances passed!")


def benchmark_and_plot_knapsack(save_path: str = "day07/knapsack_runtime.png") -> None:
    print("\n=== Knapsack DP Runtime Benchmark (cap = 1000) ===")
    rng = random.Random(123)
    cap = 1000
    ns = [50, 100, 200]
    workloads = []
    runtimes = []

    for n in ns:
        values = [rng.randint(1, 100) for _ in range(n)]
        weights = [rng.randint(1, 100) for _ in range(n)]

        repeats = 5
        t0 = time.perf_counter()
        for _ in range(repeats):
            knapsack_dp(values, weights, cap)
        elapsed = (time.perf_counter() - t0) / repeats

        nxcap = n * cap
        workloads.append(nxcap)
        runtimes.append(elapsed)
        print(f"n={n:<3} | cap={cap} | n*cap={nxcap:<7} | runtime={elapsed:.6f}s")

    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.plot(workloads, runtimes, marker="o", linewidth=2, color="#1f77b4")
    ax.set_title("0/1 Knapsack DP Runtime vs. Table Size (n × cap)")
    ax.set_xlabel("n × cap (DP states)")
    ax.set_ylabel("Mean Runtime (seconds)")
    ax.grid(True, linestyle="--", alpha=0.6)
    fig.tight_layout()
    fig.savefig(save_path, dpi=150)
    print(f"Saved runtime plot to {save_path}")


if __name__ == "__main__":
    benchmark_fib()
    verify_knapsack(20)
    benchmark_and_plot_knapsack()