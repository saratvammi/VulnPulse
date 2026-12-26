import re
import joblib
import numpy as np
import pandas as pd
import streamlit as st
from scipy.sparse import hstack

st.set_page_config(page_title="VulnPulse")

@st.cache_resource
def load_model():
    return joblib.load("vulnpulse_model.joblib")

saved = load_model()

st.title("VulnPulse")
st.write("Which software weaknesses should be fixed first? Paste a description to see how it ranks.")

text = st.text_area("Weakness description", height=150,
    value="A stack-based buffer overflow in a VPN gateway allows a remote unauthenticated attacker to run code.")
score = st.slider("Severity score (CVSS)", 0.0, 10.0, 9.8, 0.1)
vector = st.selectbox("Where can the attack come from?", ["NETWORK", "ADJACENT_NETWORK", "LOCAL", "PHYSICAL", "Missing"])
login = st.selectbox("Login level needed", ["NONE", "LOW", "HIGH", "Missing"])
action = st.selectbox("Must a user do something?", ["NONE", "REQUIRED", "Missing"])

if st.button("Check ranking"):
    if not text.strip():
        st.warning("Please enter a description.")
        st.stop()

    # Remove sentences that mention known attacks, as in training
    clue = re.compile(saved["clue"], re.IGNORECASE)
    sentences = re.split(r"(?<=[.!?])\s+|\n+", text)
    cleaned = " ".join(s for s in sentences if not clue.search(s))
    if not cleaned.strip():
        st.warning("This text only says that an attack happened. Please describe the weakness itself.")
        st.stop()

    # Prepare the inputs in the same order as in training
    row = pd.DataFrame(0.0, index=[0], columns=saved["columns"])
    row["score"] = score / 10
    for name in ["attackVector_" + vector, "privilegesRequired_" + login, "userInteraction_" + action]:
        if name in row.columns:
            row[name] = 1.0
    word_values = saved["words"].transform([cleaned])
    inputs = hstack([word_values, row.values]).tocsr()

    # Compare with the test weaknesses
    risk = saved["model"].predict_proba(inputs)[0, 1]
    percent = np.searchsorted(saved["test_scores"], risk) / len(saved["test_scores"]) * 100
    st.metric("Ranks above this share of 2026 test weaknesses", f"{percent:.1f}%")

    # Show the words that raised the result
    effect = word_values.toarray()[0] * saved["model"].coef_[0][:word_values.shape[1]]
    names = saved["words"].get_feature_names_out()
    top = [names[i] for i in np.argsort(-effect)[:5] if effect[i] > 0]
    st.write("Words that raised the ranking:", ", ".join(top) if top else "none")

st.caption("Research demo. The ranking is not a probability of attack, and the model misses many attacked weaknesses. Do not use it as the only basis for security decisions.")
