import streamlit as st
import pandas as pd
from datetime import datetime
from src.agent import WaterIntakeAgent
from src.database import log_intake, get_intake_history


if "tracker_started" not in st.session_state:
    st.session_state.tracker_started = False


#welcome section
if not st.session_state.tracker_started:
    st.title("Welcome to the Daily Water Intake Tracker!")
    st.markdown(""" track your daily hydration with help of AI assistant.
                log your intake, get feedback and stay healthy effortless !""")
    
    if st.button("Start Tracking"):
        st.session_state.tracker_started = True
        st.experimental_rerun()
else:
    st.title("Daily Water Intake Dashboard")
    st.sidebar.header("log your Water Intake ")
    user_id = st.sidebar.text_input("User ID:", value="sahar")
    intake_ml = st.sidebar.number_input("Water Intake (ml):", min_value=0, step=100)
    
    
    if st.sidebar.button("Submit"):
        if user_id and intake_ml:
            log_intake(user_id, intake_ml)
            st.success(f"Logged {intake_ml}ml for user {user_id}")
             
            agent = WaterIntakeAgent()
            feedack = agent.analyse_Intake(intake_ml)
            st.info(f"AI Feedback: {feedack}")

    
    st.markdown("***")
    
    
    #Histiory section
    st.header("Water Intake History")
    if user_id: 
        history = get_intake_history(user_id)
        if history:
            dates = [datetime.strptime(record[1], '%Y-%m-%d') for record in history]
            intake_values = [record[0] for record in history]
            df = pd.DataFrame({
                'Date': dates,
                'Intake (ml)': intake_values
            })
            st.dataframe(df)
            st.line_chart(df.set_index('Date'))
            
        else:
            st.warning("No intake history found , Please log your intake first.")