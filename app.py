
import streamlit as st
import subprocess

st.set_page_config(page_title="DevOps Control Panel", layout="wide")

def run_command(command):
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        return result.stdout if result.stdout else result.stderr
    except Exception as e:
        return str(e)

tabs = st.tabs(["💻 Linux & Docker", "☁️ AWS Services"])

with tabs[0]:
    st.header("Linux & Docker Commands")
    with st.expander("📅 Basic Commands"):
        if st.button("Show Date"):
            st.code(run_command("date"))
        if st.button("Show Calendar"):
            st.code(run_command("cal"))
    with st.expander("🐳 Docker Management"):
        container_name = st.text_input("Container Name", key="docker_start")
        if st.button("Start Docker Container"):
            st.code(run_command(f"docker start {container_name}"))
        if st.button("Stop Docker Container"):
            st.code(run_command(f"docker stop {container_name}"))

with tabs[1]:
    st.header("AWS Services")
    with st.expander("EC2 Instances"):
        if st.button("List EC2 Instances"):
            st.write("AWS EC2 listing functionality goes here.")
        if st.button("Launch EC2 Instance"):
            st.write("AWS EC2 launching functionality goes here.")
