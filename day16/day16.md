# Day 16 — More Modeling Exercises

## 5-Line Summary
1. Read the **pymoo `Problem` definition** docs to see how decision variables, objectives ($F$), and inequality constraints ($G \le 0$) are structured in Python.
2. Formulated the **Capacitated VRP (CVRP)** with $K$ vehicles of capacity $Q$, flow conservation, and MTZ load/subtour-elimination constraints.
3. Formulated **single-machine scheduling** to minimize total tardiness $\sum T_j$ using continuous completion/tardiness variables and binary big-$M$ precedence variables.
4. Formulated **feature selection** as a binary black-box, stochastic optimization problem balancing validation $\text{error}(x)$ against a sparsity penalty $\lambda \sum x_i$.
5. Compiled a **5-row summary table** in `models.md` comparing all five models from Days 15–16 across variable type, constraints, objective, NP-hardness, and determinism.

## Self-Check Answers
- **Which of the five problems are black-box in practice?**
  **Feature selection** is inherently black-box in practice because $\text{error}(x)$ requires running a training and cross-validation pipeline rather than evaluating a closed-form algebraic expression. (The other four—Knapsack, Portfolio/TSP, CVRP, and Scheduling—are white-box mathematical programs with explicit algebraic objectives and constraints.)
- **Which are mixed discrete–continuous?**
  **CVRP** (binary routing edges $x_{ijk} \in \{0,1\}$ + continuous cumulative load variables $u_{ik} \in [0, Q]$) and **Single-Machine Scheduling** (binary precedence decisions $y_{ij} \in \{0,1\}$ + continuous completion/tardiness variables $C_j, T_j \ge 0$) are both mixed-integer linear programs (MILPs).
- **What changes if travel times are random?**
  The problem shifts from **deterministic** to **stochastic** (e.g., Stochastic VRP). You can no longer evaluate a single fixed objective $c_{ij} x_{ijk}$; instead you must optimize an **expected value** $\mathbb{E}[L(x, \xi)]$, a risk-averse measure (like CVaR), or use **chance constraints** (e.g., $P(\text{route duration} \le T_{\max}) \ge 1 - \alpha$) via Monte Carlo simulation or stochastic programming.