import streamlit as st

from siem_analyzer import analyze_siem_log
from soc_triage import soc_triage
from malware_checker import check_hash
from cve_lookup import lookup_cve
from phishing_detector import detect_phishing

st.set_page_config(
    page_title="Aegis AI Agent",
    page_icon="🛡️",
    layout="centered"
)

st.title("🛡️ Aegis AI Agent")
st.caption("• SIEM • SOC L1 • Malware • Phishing •")

menu = st.sidebar.selectbox(
    "Select Module",
    [
        "SIEM Log Analyzer",
        "SOC Alert Triage",
        "Malware Hash Checker",
        "CVE Lookup",
        "Phishing Email Detector"
    ]
)

st.divider()

# ---------------- SIEM ----------------
if menu == "SIEM Log Analyzer":
    log = st.text_area("Paste SIEM Log")
    if st.button("Analyze Log"):
        result = analyze_siem_log(log)
        severity, action = soc_triage(result)

        st.success(f"Analysis: {result}")
        st.warning(f"Severity: {severity}")
        st.info(f"Action: {action}")

# ---------------- SOC ----------------
elif menu == "SOC Alert Triage":
    alert = st.text_input("Enter Alert")
    if st.button("Check Severity"):
        severity, action = soc_triage(alert)
        st.warning(f"Severity: {severity}")
        st.info(f"Recommended Action: {action}")

# ---------------- HASH ----------------
elif menu == "Malware Hash Checker":
    hash_value = st.text_input("Enter File Hash (MD5)")
    if st.button("Check Hash"):
        result = check_hash(hash_value)
        if result == "MALICIOUS":
            st.error("🚨 Malware Detected")
        else:
            st.success("✅ File is Clean")

# ---------------- CVE ----------------
elif menu == "CVE Lookup":
    cve = st.text_input("Enter CVE ID")
    if st.button("Search CVE"):
        st.info(lookup_cve(cve))

# ---------------- PHISHING ----------------
elif menu == "Phishing Email Detector":
    email = st.text_area("Paste Email Content")
    if st.button("Analyze Email"):
        result = detect_phishing(email)
        if result == "PHISHING":
            st.error("🚨 Phishing Email Detected")
        else:
            st.success("✅ Legit Email")
