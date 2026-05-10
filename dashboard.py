import streamlit as st
import requests
from fusion_engine import detect_bruteforce, detect_dos
from ai_analyst import generate_security_summary

# -----------------------------
# CONFIG
# -----------------------------
API_BASE = "https://siem-api.onrender.com"

LOGS_URL = f"{API_BASE}/api/logs"
CLEAR_URL = f"{API_BASE}/api/clear-logs"
BLOCKED_URL = f"{API_BASE}/api/blocked"

st.set_page_config(page_title="Threat Fusion SOC", layout="wide")

st.title("🚨 Unified Threat Intelligence & AI-SIEM Platform")

# -----------------------------
# CLEAR LOGS BUTTON (FIXED)
# -----------------------------
col1, col2 = st.columns([6, 1])

with col2:
    if st.button("🗑 Clear Logs"):

        try:
            response = requests.delete(CLEAR_URL, timeout=15)

            if response.status_code == 200:
                st.success("Logs and blocked IPs cleared successfully.")
                st.rerun()
            else:
                st.error(f"Clear failed. Status: {response.status_code}")

        except Exception as e:
            st.error("Failed to clear logs.")
            st.write(e)
# -----------------------------
# FETCH LOGS
# -----------------------------
logs = []

try:
    response = requests.get(LOGS_URL, timeout=60)
    if response.status_code == 200:
        logs = response.json()
    else:
        st.warning("API returned unexpected status.")
except Exception as e:
    st.warning("⚠ API may be sleeping (Render Free Plan).")
    st.write(e)

# -----------------------------
# SUMMARY
# -----------------------------
st.subheader("📊 Live Log Summary")
st.metric("Total Logs", len(logs))

st.markdown("---")

# -----------------------------
# DETECTION ENGINE
# -----------------------------
bruteforce_alerts = detect_bruteforce(logs)
dos_alerts = detect_dos(logs)

if bruteforce_alerts:
    st.error("🚨 Brute Force Attack Detected")

if dos_alerts:
    st.error("🔥 DoS Attack Detected")

sql_alerts = [log for log in logs if log["event_type"] == "sql_injection"]
xss_alerts = [log for log in logs if log["event_type"] == "xss_attack"]

if sql_alerts:
    st.error("🚨 SQL Injection Attack Detected")

if xss_alerts:
    st.warning("⚠ XSS Attack Detected")

if not bruteforce_alerts and not dos_alerts:
    st.success("✅ No Active Threats Detected")


st.markdown("---")

# -----------------------------
# BLOCKED IPS
# -----------------------------
st.subheader("🛡 Blocked IPs")

try:
    blocked_data = requests.get(BLOCKED_URL, timeout=10).json()
    blocked_ips = blocked_data.get("blocked_ips", [])
except:
    blocked_ips = []

if blocked_ips:
    for ip in blocked_ips:
        st.error(f"🚫 {ip}")
else:
    st.success("No blocked IPs.")

st.markdown("---")

# -----------------------------
# RAW LOGS VIEW
# -----------------------------
with st.expander("📄 View Raw Logs"):
    if logs:
        for log in logs:
            st.write(f"Event: {log['event_type']}")
            st.write(f"User: {log['username']}")
            st.write(f"Status: {log['status']}")
            st.write(f"IP: {log['ip']}")

            if "geo" in log:
                geo = log["geo"]
                st.write(f"Country: {geo.get('country')}")
                st.write(f"City: {geo.get('city')}")
                st.write(f"ISP: {geo.get('isp')}")

            st.markdown("---")
    else:
        st.write("No logs available.")

st.markdown("---")

# -----------------------------
# AI THREAT ANALYSIS SECTION
# -----------------------------
st.subheader("🧠 AI Threat Intelligence (Local LLM)")

if st.button("Generate AI Threat Report"):

    if not logs:
        st.warning("No logs available for analysis.")
    else:
        with st.spinner("Analyzing logs using Local LLM..."):
            summary = generate_security_summary(logs)

        st.text_area(
            "AI Security Analysis Report",
            summary,
            height=400
        )

st.markdown("---")

st.caption("Threat Fusion AI-SIEM | Local LLM Powered SOC Assistant")