# Continue from Day 15: More Combinatorial Optimization Models

---

## 3. Capacitated Vehicle Routing Problem (CVRP)

### Sets & Parameters
- **Depot:** node $0$.
- **Customers:** $V_C = \{1, 2, \dots, n\}$, and full node set $V = \{0\} \cup V_C$.
- **Vehicles:** $K$ identical vehicles, each with capacity $Q > 0$.
- **Demand:** $q_i > 0$ for each customer $i \in V_C$ ($q_0 = 0$).
- **Travel cost / distance:** $c_{ij} \ge 0$ for traveling from node $i$ to node $j$.

### Decision Variables
- $x_{ijk} \in \{0, 1\}$: equals $1$ if vehicle $k \in \{1, \dots, K\}$ travels directly from node $i$ to node $j$, and $0$ otherwise.
- $u_{ik} \in [0, Q]$: auxiliary load variable (MTZ subtour-elimination) tracking cumulative demand served by vehicle $k$ after visiting customer $i$.

### Objective Function
Minimize total distance traveled across all vehicles:
$$\min_{x, u} \; \sum_{k=1}^{K} \sum_{i \in V} \sum_{j \in V, \, j \neq i} c_{ij} \, x_{ijk}$$

### Constraints
1. **Each customer visited exactly once:**
   $$\sum_{k=1}^{K} \sum_{j \in V, \, j \neq i} x_{ijk} = 1 \quad \forall i \in V_C$$
2. **Flow conservation (if a vehicle enters a node, it leaves it):**
   $$\sum_{i \in V, \, i \neq h} x_{ihk} = \sum_{j \in V, \, j \neq h} x_{hjk} \quad \forall h \in V, \; \forall k \in \{1,\dots,K\}$$
3. **Depot departure and return (at most one route per vehicle):**
   $$\sum_{j \in V_C} x_{0jk} \le 1, \quad \sum_{i \in V_C} x_{i0k} \le 1 \quad \forall k \in \{1,\dots,K\}$$
4. **Vehicle capacity & subtour elimination (MTZ formulation):**
   $$u_{ik} + q_j - Q(1 - x_{ijk}) \le u_{jk} \quad \forall i, j \in V_C, \, i \neq j, \; \forall k$$
   $$q_i \le u_{ik} \le Q \quad \forall i \in V_C, \; \forall k$$
5. **Integrality:**
   $$x_{ijk} \in \{0, 1\} \quad \forall i, j \in V, \, i \neq j, \; \forall k$$

---

## 4. Single-Machine Scheduling (Minimizing Total Tardiness)

### Sets & Parameters
- **Jobs:** $J = \{1, 2, \dots, n\}$ to be processed on a single machine (no preemption, one job at a time).
- **Processing time:** $p_j > 0$ for job $j \in J$.
- **Due date:** $d_j \ge 0$ for job $j \in J$.
- **Big-$M$ constant:** $M \ge \sum_{j=1}^n p_j$.

### Decision Variables
- $C_j \ge 0$: completion time of job $j \in J$.
- $T_j \ge 0$: tardiness of job $j$, defined as $\max(0, C_j - d_j)$.
- $y_{ij} \in \{0, 1\}$: equals $1$ if job $i$ is scheduled before job $j$ ($i < j$), and $0$ otherwise.

### Objective Function
Minimize total tardiness across all jobs:
$$\min_{C, T, y} \; \sum_{j=1}^{n} T_j$$

### Constraints
1. **Processing time lower bound:**
   $$C_j \ge p_j \quad \forall j \in J$$
2. **Non-overlapping (disjunctive) constraints on the single machine:**
   $$C_j \ge C_i + p_j - M(1 - y_{ij}) \quad \forall i < j$$
   $$C_i \ge C_j + p_i - M y_{ij} \quad \forall i < j$$
3. **Tardiness definition:**
   $$T_j \ge C_j - d_j, \quad T_j \ge 0 \quad \forall j \in J$$
4. **Domain / integrality:**
   $$y_{ij} \in \{0, 1\} \quad \forall i < j; \qquad C_j, T_j \ge 0 \quad \forall j \in J$$

---

## 5. Feature Selection (Sparse Model Selection)

### Parameters & Notation
- **Candidate features:** $d$ features.
- **Regularization weight:** $\lambda > 0$ controlling the trade-off between prediction error and model sparsity.
- **Validation error oracle:** $\text{error}(x)$, evaluated by training and scoring a machine learning model using only the subset of features where $x_i = 1$ (e.g., via $k$-fold cross-validation).

### Decision Variables
- $x = (x_1, \dots, x_d) \in \{0, 1\}^d$, where $x_i = 1$ if feature $i$ is selected and $0$ otherwise.

### Objective Function
$$\min_{x \in \{0, 1\}^d} \; \text{error}(x) + \lambda \sum_{i=1}^{d} x_i$$

### Constraints
- Binary domain only (optionally a budget constraint $\sum_{i=1}^d x_i \le k_{\max}$):
  $$x_i \in \{0, 1\} \quad \forall i \in \{1, \dots, d\}$$

### Special Properties
- **Black-box:** $\text{error}(x)$ has no closed-form algebraic expression or gradient—evaluating it requires running an external training/validation pipeline.
- **Stochastic:** Because of random train/validation splits, minibatching, or randomized model initialization/training, evaluating the same binary vector $x$ twice can yield slightly different $\text{error}(x)$ values.

---

## Summary Table (Days 15–16)

| Problem | Variable Type | Constraint Type | Objective | Known NP-Hard? | Deterministic or Stochastic |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. 0/1 Knapsack / Allocation** *(Day 15)* | Binary ($x_i \in \{0,1\}$) | Linear inequality (capacity) | Linear (maximize value) | **Yes** (weakly NP-hard; pseudo-polynomial DP) | Deterministic |
| **2. Portfolio Optimization / TSP** *(Day 15)* | Continuous ($w_i \in \mathbb{R}_{\ge 0}$) for Portfolio; Binary ($x_{ij} \in \{0,1\}$) for TSP | Linear equality/inequality (Portfolio); Linear + subtour elimination (TSP) | Quadratic / convex (Portfolio); Linear (TSP) | Portfolio: **No** (P / convex QP); TSP: **Yes** | Deterministic (with fixed estimates) |
| **3. Capacitated VRP (CVRP)** | Mixed discrete–continuous ($x_{ijk} \in \{0,1\}$, $u_{ik} \in \mathbb{R}_{\ge 0}$) | Linear equality, flow conservation, capacity & MTZ subtour elimination | Linear (minimize total distance) | **Yes** (strongly NP-hard) | Deterministic (in standard form) |
| **4. Single-Machine Scheduling (Tardiness)** | Mixed discrete–continuous ($y_{ij} \in \{0,1\}$, $C_j, T_j \in \mathbb{R}_{\ge 0}$) | Linear disjunctive (big-$M$) & tardiness bounds | Linear (minimize total tardiness) | **Yes** (NP-hard) | Deterministic |
| **5. Feature Selection** | Binary ($x_i \in \{0,1\}^d$) | Box / binary (optional cardinality limit) | Black-box error + linear sparsity penalty | **Yes** (combinatorial $2^d$ search; NP-hard in general) | **Stochastic** (noisy CV / training) |