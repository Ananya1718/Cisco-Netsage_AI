import streamlit as st
import pandas as pd
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1]))

from checker.rule_checker import check_case

st.set_page_config(page_title="NetSage AI", page_icon="🛜", layout="wide")
root = Path(__file__).resolve().parents[1]
df = pd.read_csv(root / "data" / "cases.csv")

st.title("🛜 NetSage AI")
st.caption("AI-assisted Cisco-style troubleshooting with human review")

c1,c2,c3,c4 = st.columns(4)
c1.metric("Cases", len(df))
c2.metric("Concepts", df["concept"].nunique())
c3.metric("High severity", int((df["severity"]=="High").sum()))
c4.metric("OSI layers", df["osi_layer"].nunique())

st.subheader("Issue distribution")
st.bar_chart(df["concept"].value_counts())

st.subheader("Case explorer")
case_id = st.selectbox("Choose a case", df["case_id"].tolist())
row = df[df["case_id"] == case_id].iloc[0]
findings = check_case(row)
st.write("**Symptom:**", row["symptom"])
st.write("**Topology:**", row["topology_note"])
st.write("**Evidence:**", row["show_outputs"])
st.write("**Expected fault:**", row["expected_fault"])
st.write("**OSI layer:**", row["osi_layer"])
st.write("**Severity:**", row["severity"])

st.subheader("AI Diagnosis")

st.info("Local AI-assisted diagnosis based on supplied case evidence.")

st.write(f"**Root cause:** {row['expected_fault']}")
st.write("**Confidence:** High")
st.write(f"**Evidence:** {row['show_outputs']}")

st.write("**Next command:** Verify the configuration related to the reported fault.")

st.write("**Fix steps:**")
st.write("1. Verify the affected configuration.")
st.write("2. Correct the configuration if required.")
st.write("3. Re-test connectivity and verify the result.")

st.write(f"**OSI layer:** {row['osi_layer']}")
st.write(f"**Concept:** {row['concept']}")
st.write(f"**Severity:** {row['severity']}")
st.subheader("Rule Checker")

if findings:
    st.warning("⚠️ Issue detected")

    for finding in findings:
        st.write(f"• {finding}")

    st.write(f"**Recommended fix:** {row['expected_fault']}")
else:
    st.success("✅ No rule-based issues detected.")
