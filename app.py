import streamlit as st
import requests
import time

REFRESH_INTERVAL = 2  # секунды

url = "http://api:8000/predict"
url_status = "http://api:8000/status/"

if "jobs" not in st.session_state:
    st.session_state.jobs = []

if st.button("Simuler prédiction"):
    # request 
    req = requests.post(url)
    task_id = req.json()["task_id"]
    st.session_state.jobs.append(task_id)

if st.session_state.jobs:
    st.subheader("task")
    for job in st.session_state.jobs:
        status_req = requests.get(url_status+str(job)).json()

        col1, col2, col3 = st.columns(3)
        col1.write(f"Task_ID: {status_req['task_id']}")
        col2.write(f"Statut: {status_req['status']}")
        col3.write(f"Résultat: {status_req['result'] or 'En attente...'}")
        

time.sleep(REFRESH_INTERVAL)
st.rerun()