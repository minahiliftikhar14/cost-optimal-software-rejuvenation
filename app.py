import streamlit as st
import pandas as pd
import time
import random

# Page Title & Config
st.set_page_config(
    page_title="Software Rejuvenation Simulator",
    page_icon="🤖",
    layout="wide"
)

# 1. CONFIGURATION & CONSTANTS
STATE_HEALTHY = 0
STATE_DEGRADED = 1
STATE_FAILED = 2

# Sidebar Controls for Mathematical Parameters
st.sidebar.header("⚙️ Cost Model Parameters")
C_REJU = st.sidebar.number_input("Rejuvenation Cost ($)", value=50.0)
C_PENALTY = st.sidebar.number_input("Degraded Penalty ($)", value=20.0)
C_FAIL = st.sidebar.number_input("Failure Cost ($)", value=1000.0)
GAMMA = st.sidebar.slider("Discount Factor (γ)", 0.5, 0.99, 0.90)

# 2. EYE-PART: Classifier
def classify_state(ram_usage, model_accuracy):
    if ram_usage >= 95.0 or model_accuracy < 70.0:
        return STATE_FAILED
    elif ram_usage >= 80.0 or model_accuracy < 85.0:
        return STATE_DEGRADED
    return STATE_HEALTHY

# 3. BRAIN-PART: Markov Chain & Bellman Engine
def get_transition_probabilities(current_state, action):
    if action == 1:  # Rejuvenate
        return {STATE_HEALTHY: 1.0, STATE_DEGRADED: 0.0, STATE_FAILED: 0.0}
    
    if current_state == STATE_HEALTHY:
        return {STATE_HEALTHY: 0.7, STATE_DEGRADED: 0.3, STATE_FAILED: 0.0}
    elif current_state == STATE_DEGRADED:
        return {STATE_HEALTHY: 0.0, STATE_DEGRADED: 0.2, STATE_FAILED: 0.8}
    else:
        return {STATE_HEALTHY: 0.0, STATE_DEGRADED: 0.0, STATE_FAILED: 1.0}

def bellman_solver(current_state):
    V_future = {STATE_HEALTHY: 0.0, STATE_DEGRADED: 150.0, STATE_FAILED: 1000.0}
    
    # Action 0: Maintain
    r_0 = 0.0 if current_state == STATE_HEALTHY else (C_PENALTY if current_state == STATE_DEGRADED else C_FAIL)
    p_0 = get_transition_probabilities(current_state, action=0)
    total_cost_action_0 = r_0 + (GAMMA * sum(prob * V_future[nxt] for nxt, prob in p_0.items()))
    
    # Action 1: Rejuvenate
    r_1 = C_REJU
    p_1 = get_transition_probabilities(current_state, action=1)
    total_cost_action_1 = r_1 + (GAMMA * sum(prob * V_future[nxt] for nxt, prob in p_1.items()))
    
    if total_cost_action_1 < total_cost_action_0:
        return 1, total_cost_action_1
    return 0, total_cost_action_0

# UI HEADER
st.title("🛡️ Real-Time ML Pipeline Rejuvenation Simulator")
st.caption("MEXT Research Proposal | Markov Decision Process (MDP) & Bellman Optimality Engine")

st.markdown("---")

# Layout: 2 Columns
col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("📊 Live Telemetry Inputs")
    ram = st.slider("RAM Usage (%)", 40.0, 100.0, 60.0)
    accuracy = st.slider("ML Model Accuracy (%)", 60.0, 100.0, 98.0)
    
    current_state = classify_state(ram, accuracy)
    action, expected_cost = bellman_solver(current_state)
    
    state_names = {0: "HEALTHY 🟢", 1: "DEGRADED 🟡", 2: "FAILED 🔴"}
    
    st.markdown("### Decision Engine State")
    st.metric(label="Detected System State", value=state_names[current_state])
    
    if action == 1:
        st.error(f"🚨 **BRAIN DECISION: RESTART SYSTEM**\n\nOptimal Expected Cost: **${expected_cost:.2f}**")
    else:
        st.success(f"✅ **BRAIN DECISION: MAINTAIN PIPELINE**\n\nOptimal Expected Cost: **${expected_cost:.2f}**")

with col2:
    st.subheader("📈 Live Aging Simulation (15 Time Steps)")
    if st.button("▶️ Run Automated Simulation"):
        sim_ram = 60.0
        sim_acc = 98.0
        history = []
        
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        for tick in range(1, 16):
            c_state = classify_state(sim_ram, sim_acc)
            act, cost = bellman_solver(c_state)
            
            history.append({
                "Step": tick,
                "RAM (%)": round(sim_ram, 1),
                "Accuracy (%)": round(sim_acc, 1),
                "State": state_names[c_state],
                "Decision": "RESTART" if act == 1 else "MAINTAIN",
                "Expected Cost ($)": round(cost, 2)
            })
            
            if act == 1:
                sim_ram = 60.0
                sim_acc = 98.0
            else:
                sim_ram += random.uniform(4.0, 8.0)
                sim_acc -= random.uniform(1.5, 4.0)
                
            progress_bar.progress(tick / 15)
            status_text.text(f"Running Time Step {tick}/15...")
            time.sleep(0.3)
            
        df = pd.DataFrame(history)
        st.dataframe(df, use_container_width=True)
        st.line_chart(df.set_index("Step")[["RAM (%)", "Accuracy (%)"]])