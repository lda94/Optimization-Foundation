import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

OUT_DIR = Path(__file__).parent
RNG = np.random.default_rng(42)


# ---------------------------------------------------------------------------
# 1. Law of Large Numbers (10^5 coin flips)
# ---------------------------------------------------------------------------
def lln_coin_flips(n_flips: int = 100_000, p: float = 0.5) -> None:
    
    flips = RNG.binomial(n=1, p=p, size=n_flips)

    running_mean = np.cumsum(flips) / np.arange(1, n_flips + 1)

    # Plot
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(running_mean, label="Running mean", linewidth=0.8)
    ax.axhline(p, color="red", linestyle="--", label=f"True p = {p}")
    ax.set_xscale("log")
    ax.set_xlabel("Number of flips (log scale)")
    ax.set_ylabel("Running mean")
    ax.set_title("Law of Large Numbers: Coin Flips")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(OUT_DIR / "lln_coin_flips.png", dpi=150)
    plt.close(fig)
    print(f"[LLN] Final mean after {n_flips} flips: {running_mean[-1]:.5f}")


# ---------------------------------------------------------------------------
# 2. 1D Gaussian (10^5 samples + PDF overlay)
# ---------------------------------------------------------------------------
def gaussian_1d(n_samples: int = 100_000, mu: float = 0.0, sigma: float = 1.0) -> None:
    samples = RNG.normal(loc=mu, scale=sigma, size=n_samples)

    # Theoretical PDF
    xs = np.linspace(mu - 4 * sigma, mu + 4 * sigma, 400)
    pdf = (1.0 / (sigma * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((xs - mu) / sigma) ** 2)

    # Plot
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.hist(samples, bins=100, density=True, alpha=0.6, label="Histogram (samples)")
    ax.plot(xs, pdf, color="red", linewidth=2, label="True PDF")
    ax.set_title(f"1D Gaussian N({mu}, {sigma**2})")
    ax.set_xlabel("x")
    ax.set_ylabel("Density")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(OUT_DIR / "gaussian_1d.png", dpi=150)
    plt.close(fig)
    print(f"[1D Gaussian] Sample mean: {samples.mean():.4f}, std: {samples.std():.4f}")


# ---------------------------------------------------------------------------
# 3. 2D Gaussian (empirical vs. true covariance)
# ---------------------------------------------------------------------------
def gaussian_2d(n_samples: int = 100_000) -> None:
    mean = np.array([1.0, -2.0])
    cov_true = np.array([
        [2.0, 0.8],
        [0.8, 1.5],
    ])

    samples = RNG.multivariate_normal(mean=mean, cov=cov_true, size=n_samples)

    cov_emp = np.cov(samples, rowvar=False)

    print("\n[2D Gaussian]")
    print("True covariance:\n", cov_true)
    print("Empirical covariance:\n", np.round(cov_emp, 4))
    print("Max abs diff:", np.max(np.abs(cov_emp - cov_true)))


# ---------------------------------------------------------------------------
# 4. Three Bayes Problems (hand vs. simulation)
# ---------------------------------------------------------------------------
def bayes_medical_test(n_sim: int = 100_000) -> tuple[float, float]:
    """
    Example setup:
      P(D) = 0.01 (disease prevalence)
      P(+ | D) = 0.99 (sensitivity)
      P(+ | ~D) = 0.05 (false positive rate)
    Find: P(D | +)
    """
    p_d = 0.01
    p_pos_given_d = 0.99
    p_pos_given_not_d = 0.05

    # TODO: replace with your hand-derived formula
    p_exact = p_d * p_pos_given_d / (p_d * p_pos_given_d + (1 - p_d) * p_pos_given_not_d)

    # TODO: simulate
    has_disease = RNG.random(n_sim) < p_d
    test_pos = np.where(
        has_disease,
        RNG.random(n_sim) < p_pos_given_d,
        RNG.random(n_sim) < p_pos_given_not_d,
    )
    p_sim = float(np.sum(has_disease & test_pos) / np.sum(test_pos))
    return p_exact, p_sim


def bayes_spam_filter(n_sim: int = 100_000) -> tuple[float, float]:
    """
    Example setup:
      P(Spam) = 0.20
      P("free" | Spam) = 0.60
      P("free" | Ham) = 0.05
    Find: P(Spam | "free")
    """
    p_spam = 0.20
    p_word_given_spam = 0.60
    p_word_given_ham = 0.05

    # TODO: replace with your hand-derived formula
    p_exact = p_spam * p_word_given_spam / (p_spam * p_word_given_spam + (1 - p_spam) * p_word_given_ham)

    # TODO: simulate
    is_spam = RNG.random(n_sim) < p_spam
    has_word = np.where(
        is_spam,
        RNG.random(n_sim) < p_word_given_spam,
        RNG.random(n_sim) < p_word_given_ham,
    )
    p_sim = float(np.sum(is_spam & has_word) / np.sum(has_word))
    return p_exact, p_sim


def bayes_two_urns(n_sim: int = 100_000) -> tuple[float, float]:
    """
    Example setup:
      Choose Urn 1 or Urn 2 with equal probability (0.5).
      Urn 1: 3 red, 7 blue  -> P(Red | Urn 1) = 0.3
      Urn 2: 8 red, 2 blue  -> P(Red | Urn 2) = 0.8
    Find: P(Urn 1 | Red)
    """
    p_u1 = 0.5
    p_red_given_u1 = 0.3
    p_red_given_u2 = 0.8

    # TODO: replace with your hand-derived formula
    p_exact = p_u1 * p_red_given_u1 / (p_u1 * p_red_given_u1 + (1 - p_u1) * p_red_given_u2)

    # TODO: simulate
    in_u1 = RNG.random(n_sim) < p_u1
    is_red = np.where(
        in_u1,
        RNG.random(n_sim) < p_red_given_u1,
        RNG.random(n_sim) < p_red_given_u2,
    )
    p_sim = float(np.sum(in_u1 & is_red) / np.sum(is_red))
    return p_exact, p_sim


if __name__ == "__main__":
    lln_coin_flips()
    gaussian_1d()
    gaussian_2d()

    print("\n[Bayes Verification]")
    for name, fn in [
        ("Medical test", bayes_medical_test),
        ("Spam filter", bayes_spam_filter),
        ("Two urns", bayes_two_urns),
    ]:
        exact, sim = fn()
        if exact is None:
            print(f"  {name}: sim = {sim:.4f} (TODO: fill in p_exact)")
        else:
            diff = abs(sim - exact)
            status = "PASS" if diff < 0.01 else "CHECK"
            print(f"  {name}: exact = {exact:.4f}, sim = {sim:.4f}, diff = {diff:.4f} [{status}]")
            assert diff < 0.01, f"{name} simulation differs by more than 1%!"