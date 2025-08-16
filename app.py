import streamlit as st
import random

# ---- Session State Initialization ----
if "history" not in st.session_state:
    st.session_state.history = []
if "predictions" not in st.session_state:
    st.session_state.predictions = {"20": None, "50": None, "100": None}

# ---- Utility Functions ----
def count_unders(crashes, window, threshold=2.0):
    """Count unders (crashes below threshold) in the last `window` crashes."""
    if len(crashes) < window:
        return None
    recent = crashes[-window:]
    return sum(1 for c in recent if c < threshold)

def predict_from_window(crashes, window, threshold=2.0, min_unders_for_above=12):
    """Predict next outcome based on unders in last window size."""
    unders = count_unders(crashes, window, threshold)
    if unders is None:
        return None, None
    prediction = "Above" if unders >= min_unders_for_above else "Under"
    return prediction, unders

# ---- Streamlit UI ----
st.title("Crash Predictor with History & Multiple Windows")

# Input crash value
crash_value = st.number_input("Enter crash multiplier:", min_value=0.0, format="%.2f")
if st.button("Add Crash"):
    st.session_state.history.append(crash_value)

# Prediction checks for 20, 50, 100
for window, min_required in [("20", 12), ("50", 30), ("100", 60)]:
    prediction, unders = predict_from_window(
        st.session_state.history, int(window), min_unders_for_above=min_required
    )
    if prediction:
        st.session_state.predictions[window] = (prediction, unders)

# Display predictions
st.subheader("Predictions")
for window in ["20", "50", "100"]:
    pred = st.session_state.predictions[window]
    if pred:
        st.write(f"Window {window}: Prediction = **{pred[0]}** (Unders = {pred[1]})")
    else:
        st.write(f"Window {window}: Not enough data yet")

# Display history
st.subheader("Crash History")
if st.session_state.history:
    st.write(st.session_state.history)
else:
    st.write("No crashes recorded yet.")

# Clear history
if st.button("Clear History"):
    st.session_state.history = []
    st.session_state.predictions = {"20": None, "50": None, "100": None}
    st.success("History cleared.")
