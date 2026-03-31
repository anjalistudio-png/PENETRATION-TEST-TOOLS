import streamlit as st
from port_scanner import run_port_scanner
from brute_force import brute_force
from report_generator import generate_report
from dashboard import show_dashboard

st.set_page_config(page_title="Pentest Toolkit", layout="centered")

st.title("🔐 Penetration Testing Toolkit")
st.write("Built by Anjali")

# Input
target = st.text_input("Enter Target IP", "127.0.0.1")

if st.button("Start Scan"):
    st.write("### 🔎 Scanning Ports...")

    open_ports = run_port_scanner(target)

    if open_ports:
        st.success(f"Found {len(open_ports)} open ports")

        for port, banner in open_ports:
            st.write(f"Port {port} → {banner}")

    else:
        st.warning("No open ports found")

    st.write("### 🔐 Running Brute Force...")
    brute_result = brute_force("admin", "wordlist.txt")

    st.success(f"Password Found: {brute_result}")

    generate_report(open_ports, brute_result)

    st.write("### 📊 Dashboard")

    # Show simple chart inside Streamlit
    ports = [p[0] for p in open_ports]
    if ports:
        st.bar_chart(ports)