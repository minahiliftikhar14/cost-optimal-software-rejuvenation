import time
import random

# 1. CONFIGURATION & CONSTANTS (Cost Sheet)
STATE_HEALTHY = 0
STATE_DEGRADED = 1
STATE_FAILED = 2

# Costs as defined in our research plan
C_REJU = 50.0      # Proactive restart cost (Fixed)
C_PENALTY = 20.0   # Latency/Drift penalty if running degraded
C_FAIL = 1000.0    # Catastrophic crash cost
GAMMA = 0.90       # Discount factor (look-ahead weight)

# 2. EYE-PART: Telemetry & State Classifier

def classify_state(ram_usage, model_accuracy):
    """
    Simulates the ML Classifier observing the infrastructure.
    Maps high-dimensional telemetry into static states (0, 1, 2).
    """
    if ram_usage >= 95.0 or model_accuracy < 70.0:
        return STATE_FAILED
    elif ram_usage >= 80.0 or model_accuracy < 85.0:
        return STATE_DEGRADED
    return STATE_HEALTHY

# 3. BRAIN-PART: Markov Chain & Bellman Engine

def get_transition_probabilities(current_state, action):
    """
    Markov Chain Transition Probabilities P(s' | s, a).
    Returns a dictionary of {next_state: probability}
    """
    if action == 1:  # Action: Restart/Rejuvenate
        # Restarting always brings the system back to Healthy safely
        return {STATE_HEALTHY: 1.0, STATE_DEGRADED: 0.0, STATE_FAILED: 0.0}
    
    # Action: Maintain / Do Nothing (a=0)
    if current_state == STATE_HEALTHY:
        return {STATE_HEALTHY: 0.7, STATE_DEGRADED: 0.3, STATE_FAILED: 0.0}
    elif current_state == STATE_DEGRADED:
        return {STATE_HEALTHY: 0.0, STATE_DEGRADED: 0.2, STATE_FAILED: 0.8}
    else:  # Already Failed
        return {STATE_HEALTHY: 0.0, STATE_DEGRADED: 0.0, STATE_FAILED: 1.0}

def bellman_solver(current_state):
    """
    Calculates the long-term cost for both actions and chooses the minimum.
    V(s) = min [ R(s,a) + gamma * sum( P(s'|s,a) * V(s') ) ]
    Note: Using dummy/estimated future values V(s') for a single-horizon lookahead.
    """
    # Approximate downstream values for simplicity
    V_future = {STATE_HEALTHY: 0.0, STATE_DEGRADED: 150.0, STATE_FAILED: 1000.0}
    
    # --- Option 0: Do Nothing ---
    if current_state == STATE_HEALTHY:
        r_0 = 0.0
    elif current_state == STATE_DEGRADED:
        r_0 = C_PENALTY
    else:
        r_0 = C_FAIL
        
    p_0 = get_transition_probabilities(current_state, action=0)
    future_cost_0 = sum(prob * V_future[nxt] for nxt, prob in p_0.items())
    total_cost_action_0 = r_0 + (GAMMA * future_cost_0)
    
    # --- Option 1: Rejuvenate (Restart) ---
    r_1 = C_REJU
    p_1 = get_transition_probabilities(current_state, action=1)
    future_cost_1 = sum(prob * V_future[nxt] for nxt, prob in p_1.items())
    total_cost_action_1 = r_1 + (GAMMA * future_cost_1)
    
    # Decision Logic
    if total_cost_action_1 < total_cost_action_0:
        return 1, total_cost_action_1  # Choose Restart
    return 0, total_cost_action_0      # Choose Maintain

# ==========================================
# 4. ENVIRONMENT SIMULATION (The Live System)
# ==========================================
def run_simulation():
    # Initial healthy system parameters
    ram = 60.0
    accuracy = 98.0
    state_labels = {0: "HEALTHY", 1: "DEGRADED", 2: "FAILED"}
    
    print("=" * 65)
    print("  COST-OPTIMAL SOFTWARE REJUVENATION SIMULATOR (MEXT PROPOSAL Mini-Project)")
    print("=" * 65)
    
    for tick in range(1, 16):  # Run for 15 time steps
        current_state = classify_state(ram, accuracy)
        action, expected_cost = bellman_solver(current_state)
        
        print(f"\n[Time Step {tick:02d}] Metrics -> RAM: {ram:.1f}%, Accuracy: {accuracy:.1f}%")
        print(f"            EYE-Part State  -> {state_labels[current_state]}")
        
        if action == 1:
            print(f"            Brain Decision-> RESTART (Cost Balanced: ${expected_cost:.2f})")
            # System resets because of proactive rejuvenation
            ram = 60.0
            accuracy = 98.0
            time.sleep(1)  # Simulate small reset delay
        else:
            print(f"            Brain Decision-> MAINTAIN (Cost Balanced: ${expected_cost:.2f})")
            # Simulate natural software aging (Memory leak and model drift)
            ram += random.uniform(4.0, 8.0)
            accuracy -= random.uniform(1.5, 4.0)
            
        time.sleep(0.5)

if __name__ == "__main__":
    run_simulation()