# 🛡️ Cost-Optimal Software Rejuvenation Framework for Real-Time ML Infrastructure

An empirical research prototype and interactive web dashboard implementing a **Markov Decision Process (MDP)** and **Bellman Dynamic Programming Engine** for dynamic software rejuvenation in real-time machine learning inference pipelines.

---

## 📌 Abstract & Overview

Modern real-time Machine Learning (ML) architectures experience runtime software aging (e.g., memory leaks, resource exhaustion) and operational model drift. Traditional rejuvenation strategies often rely on fixed time intervals or static thresholds, leading to unnecessary downtime or catastrophic failures.

This project proposes a two-tier decision-making framework:
1. **Telemetry & State Classifier (EYE-Part):** Continuously monitors infrastructure metrics (RAM utilization, model inference accuracy) and classifies continuous operational behavior into discrete states.
2. **Markov/Bellman Decision Engine (Brain-Part):** Evaluates long-term cumulative operational costs using dynamic transition probabilities and calculates the cost-optimal control action (`MAINTAIN` vs. `RESTART`) in real time.

---

## 🏗️ Technical Architecture & Mathematical Formulation

### 1. Discrete State Space ($S$)
* **State 0 ($\text{HEALTHY}$):** Nominal resource utilization ($\text{RAM} < 80\%$, $\text{Accuracy} \ge 85\%$).
* **State 1 ($\text{DEGRADED}$):** High resource pressure or performance loss ($80\% \le \text{RAM} < 95\%$ or $70\% \le \text{Accuracy} < 85\%$).
* **State 2 ($\text{FAILED}$):** Catastrophic system crash ($\text{RAM} \ge 95\%$ or $\text{Accuracy} < 70\%$).

### 2. Operational Cost Matrix & Hyperparameters
* $C_{\text{rejuvenation}} = \$50.00$ *(Proactive restart overhead)*
* $C_{\text{penalty}} = \$20.00$ *(Degraded performance & latency penalty)*
* $C_{\text{failure}} = \$1000.00$ *(Catastrophic failure penalty)*
* **Discount Factor ($\gamma$):** $0.90$ *(Look-ahead decision weight)*

### 3. Dynamic Programming Formulation
The control action $a \in \{\text{MAINTAIN}, \text{RESTART}\}$ is optimized at state $s$ using the Bellman Optimality Equation:

$$V(s) = \min_{a} \left[ R(s, a) + \gamma \sum_{s'} P(s' \vert{} s, a) V(s') \right]$$

---

## 📊 Interactive Web Dashboard Features (`app.py`)

* **Dynamic Cost Parameterization:** Real-time sliders to customize $C_{\text{reju}}$, $C_{\text{penalty}}$, $C_{\text{fail}}$, and discount factor ($\gamma$).
* **Live Telemetry Control:** Interactive control over live system inputs (RAM usage % and ML accuracy %).
* **15-Step Automated Rejuvenation Simulator:** Visual simulation tracking state trajectories, dynamic action selection, and preventive maintenance triggers.

---

## 📂 Repository Structure

```text
cost-optimal-software-rejuvenation/
├── app.py                # Streamlit interactive web application & dashboard
├── rejuvenation_sim.py   # Core simulation engine (EYE-Part & Bellman solver)
├── requirements.txt      # Python dependencies for deployment
├── .gitignore            # Git ignore configuration
├── LICENSE               # MIT License
└── README.md             # Project documentation

## 🚀 Installation & Local Run

### Prerequisites
Ensure Python 3.8+ is installed on your system.

### Steps
1. Clone this repository:
   ```bash
   git clone [https://github.com/minahiliftikhar14/cost-optimal-software-rejuvenation.git](https://github.com/minahiliftikhar14/cost-optimal-software-rejuvenation.git)
   cd cost-optimal-software-rejuvenation
1.Install dependencies:
pip install -r requirements.txt
2.Launch the interactive dashboard:
streamlit run app.py
