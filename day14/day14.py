import numpy as np
from scipy import stats

RNG = np.random.default_rng(42)


# ---------------------------------------------------------------------------
# 1. Gaussian MLE (mean and variance on 100 samples)
# ---------------------------------------------------------------------------
def gaussian_mle_check(n_samples: int = 100, mu_true: float = 3.0, sigma_true: float = 2.0) -> None:
    samples = RNG.normal(loc=mu_true, scale=sigma_true, size=n_samples)

    mu_mle = np.mean(samples)      # hint: sample mean
    var_mle =  np.sum((samples - mu_mle) ** 2) / n_samples   # hint: divide by n, not (n - 1)

    print("[1. Gaussian MLE]")
    print(f"  True:   mu = {mu_true:.4f}, var = {sigma_true**2:.4f}")
    if mu_mle is not None and var_mle is not None:
        print(f"  MLE:    mu = {mu_mle:.4f}, var = {var_mle:.4f}")
        print(f"  NumPy:  mu = {np.mean(samples):.4f}, var = {np.var(samples, ddof=0):.4f}")
    else:
        print("  TODO: fill in mu_mle and var_mle")


# ---------------------------------------------------------------------------
# 2. Coin MAP with Beta(2, 2) prior
# ---------------------------------------------------------------------------
def coin_map_check(heads: int = 7, tails: int = 3, alpha: float = 2.0, beta: float = 2.0) -> None:
    p_mle = heads / (heads + tails)
    p_map = (heads + alpha - 1) / (heads + tails + alpha + beta - 2)

    print("\n[2. Coin MAP]")
    print(f"  Data: {heads} heads, {tails} tails | Prior: Beta({alpha}, {beta})")
    if p_mle is not None and p_map is not None:
        print(f"  MLE = {p_mle:.4f}, MAP = {p_map:.4f}")
    else:
        print("  TODO: fill in p_mle and p_map")


# ---------------------------------------------------------------------------
# 3. 95% Bootstrap Confidence Interval (50 samples, 5,000 resamples)
# ---------------------------------------------------------------------------
def bootstrap_ci(n_samples: int = 50, n_resamples: int = 5_000, ci: float = 0.95) -> None:
    samples = RNG.normal(loc=10.0, scale=2.5, size=n_samples)
    sample_mean = float(np.mean(samples))

    # TODO: draw n_resamples bootstrap means (resample with replacement)
    boot_means = np.zeros(n_resamples)  # placeholder, replace with actual bootstrap means
    for i in range(n_resamples):
        resample = RNG.choice(samples, size=n_samples, replace=True)
        boot_means[i] = np.mean(resample)

    # TODO: compute lower and upper percentiles for the confidence interval
    lower = np.percentile(boot_means, (1 - ci) / 2 * 100)
    upper = np.percentile(boot_means, (1 + ci) / 2 * 100)

    print("\n[3. Bootstrap 95% CI]")
    print(f"  Sample mean = {sample_mean:.4f}")
    if lower is not None and upper is not None:
        print(f"  95% CI      = [{lower:.4f}, {upper:.4f}]")
    else:
        print("  TODO: fill in boot_means, lower, and upper")


# ---------------------------------------------------------------------------
# 4. Hypothesis Testing: Paired t-test vs. Wilcoxon signed-rank test
# ---------------------------------------------------------------------------
def compare_algorithms(n_seeds: int = 10) -> None:
    # Imaginary algorithm scores across the same 10 random seeds (e.g., lower = better)
    alg_a = RNG.normal(loc=1.20, scale=0.30, size=n_seeds)
    alg_b = alg_a - RNG.normal(loc=0.25, scale=0.15, size=n_seeds)

    # TODO: run paired t-test and Wilcoxon signed-rank test using scipy.stats
    t_stat, t_pval = stats.ttest_rel(alg_a, alg_b)
    w_stat, w_pval = stats.wilcoxon(alg_a, alg_b)

    print("\n[4. Hypothesis Testing (10 seeds)]")
    print(f"  Alg A mean ± std: {np.mean(alg_a):.4f} ± {np.std(alg_a, ddof=1):.4f}")
    print(f"  Alg B mean ± std: {np.mean(alg_b):.4f} ± {np.std(alg_b, ddof=1):.4f}")
    if t_pval is not None and w_pval is not None:
        print(f"  Paired t-test:    t = {t_stat:.4f}, p = {t_pval:.5f}")
        print(f"  Wilcoxon test:    W = {w_stat:.4f}, p = {w_pval:.5f}")
    else:
        print("  TODO: fill in t_stat, t_pval, w_stat, and w_pval")



if __name__ == "__main__":
    gaussian_mle_check()
    coin_map_check()
    bootstrap_ci()
    compare_algorithms()