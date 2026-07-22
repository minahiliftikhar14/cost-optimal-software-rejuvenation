# Cost-Optimal Software Rejuvenation Framework

An empirical research prototype implementing a Markov Decision Process (MDP) and Bellman dynamic programming engine for dynamic software rejuvenation in real-time machine learning infrastructure.

---

## 📌 Abstract & Overview

Modern real-time machine learning architectures experience runtime software aging (e.g., memory leaks, resource exhaustion) and operational model drift. Traditional rejuvenation strategies often rely on fixed time intervals or static thresholds, leading to unnecessary downtime or catastrophic failures.

This project proposes a two-tier decision-making framework:
1. **Telemetry & State Classifier (EYE-Part)**: Classifies continuous infrastructure metrics (RAM utilization, model inference accuracy) into discrete operational states (`HEALTHY`, `DEGRADED`, `FAILED`).
2. **Markov/Bellman Decision Engine (Brain-Part)**: Evaluates long-term operational costs using stochastic transition probabilities and selects the cost-optimal action (Proactive Rejuvenation vs. Continued Maintenance) in real time.

---

## 🏗️ Architecture & Mathematical Formulation

### State Space
- **State 0 (HEALTHY)**: Nominal resource utilization ($RAM < 80\%$, $Accuracy \ge 85\%$).
- **State 1 (DEGRADED)**: Resource pressure or accuracy drop ($80\% \le RAM < 95\%$ or $70\% \le Accuracy < 85\%$).
- **State 2 (FAILED)**: System breakdown ($RAM \ge 95\%$ or $Accuracy < 70\%$).

### Cost Matrix
- $C_{rejuvenation} = \$50.00$ (Proactive restart overhead)
- $C_{penalty} = \$20.00$ (Degraded performance/latency cost)
- $C_{failure} = \$1000.00$ (Catastrophic crash penalty)
- Discount factor $\gamma = 0.90$

### Dynamic Programming Equation
$$V(s) = \min_{a \in \{0, 1\}} \left[ R(s, a) + \gamma \sum_{s'} P(s' \vert{} s, a) V(s') \right]$$

---

## 📂 Repository Structure

```text
cost-optimal-software-rejuvenation/
├── rejuvenation_sim.py   # Core simulation engine (I-Part & Bellman solver)
├── .gitignore            # Git ignore configuration
├── LICENSE               # MIT License
└── README.md             # Project documentation
