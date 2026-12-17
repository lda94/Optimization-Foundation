# Day 13: Probability I

## 5-Line Daily Summary
1. Simulated $10^5$ fair coin flips ($p = 0.5$) and plotted the running mean on a log scale to verify the Law of Large Numbers converging toward $p$.
2. Sampled $10^5$ points from $\mathcal{N}(0, 1)$ and overlaid the theoretical PDF on a normalized histogram (`density=True`).
3. Sampled from a 2D Gaussian with a chosen covariance matrix and compared the empirical covariance (`np.cov(..., rowvar=False)`) against the true covariance.
4. Solved three Bayes' rule problems (medical test, spam filter, and two urns) both analytically and via $10^5$-trial Monte Carlo simulation.
5. Confirmed all three simulated posterior probabilities match their exact hand-derived values within the 1% tolerance threshold.

## Bayes' Rule Verification
| Problem | Query | Exact Value |
| :--- | :--- | :--- |
| **Medical test** | $P(D \mid +)$ | $\approx 0.1667$ |
| **Spam filter** | $P(\text{Spam} \mid \text{"free"})$ | $0.7500$ |
| **Two urns** | $P(\text{Urn 1} \mid \text{Red})$ | $\approx 0.2727$ |

## Self-Check Answers
* **What zero covariance implies (and does not imply):** Zero covariance implies there is no *linear* relationship between two random variables. It does **not** imply independence—two variables can have zero covariance and still have a strong nonlinear relationship.
* **Bayes' rule and term names:**
  $$P(A \mid B) = \frac{P(B \mid A)\,P(A)}{P(B)}$$
  * $P(A \mid B)$: **Posterior**
  * $P(B \mid A)$: **Likelihood**
  * $P(A)$: **Prior**
  * $P(B)$: **Evidence** (marginal likelihood)
* **$\text{Var}(aX + b)$:** Equals $a^2\,\text{Var}(X)$. Adding a constant $b$ shifts the distribution without changing its spread, while scaling by $a$ scales variance by $a^2$.