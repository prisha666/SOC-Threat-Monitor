import streamlit as st
import pandas as pd
import joblib

# 1. PAGE SETUP
st.set_page_config(page_title="SOC Threat Monitor", page_icon="🛡️", layout="wide")

# 2. LOAD THE PIPELINE
# The @st.cache_resource keeps the app lightning fast by only loading the model once
@st.cache_resource
def load_pipeline():
    return joblib.load('soc_pipeline.pkl')

pipeline = load_pipeline()

# 3. FRONT-END DASHBOARD
st.title("🛡️ SOC Threat Monitor: Bulk Log Analysis")
st.caption("🚀 Powered by a Random Forest Pipeline (Tested at 99.9% Accuracy on NSL-KDD)")
st.write("Upload a CSV file of raw network traffic logs to instantly detect anomalous or malicious connections.")

st.divider()

# Create the File Uploader Box
uploaded_file = st.file_uploader("Upload Network Traffic CSV", type=["csv"])

if uploaded_file is not None:
    # 4. READ THE UPLOADED FILE
    logs_df = pd.read_csv(uploaded_file, header=None)
    
    # If the user uploads the raw testing file with labels included, strip them off so we don't cheat
    if len(logs_df.columns) >= 42:
        X_test = logs_df.drop(columns=[41, 42], errors='ignore')
    else:
        X_test = logs_df
        
    with st.spinner("Analyzing network packets through Random Forest Pipeline..."):
        # 5. MAKE PREDICTIONS
        # The Pipeline handles all the OneHotEncoding automatically behind the scenes!
        predictions = pipeline.predict(X_test)
        
    # Add predictions back to a display dataframe
    results_df = logs_df.copy()
    results_df['Threat_Detected'] = predictions
    results_df['Status'] = results_df['Threat_Detected'].apply(lambda x: "🚨 ATTACK" if x == 1 else "✅ SAFE")
    
    # Calculate Dashboard Metrics
    total_packets = len(predictions)
    threats_found = sum(predictions)
    safe_packets = total_packets - threats_found
    
    # 6. DISPLAY RESULTS
    st.subheader("📊 Threat Detection Report")
    
    # Create 3 nice metric cards at the top
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Connections Analyzed", total_packets)
    col2.metric("Normal Traffic", safe_packets)
    col3.metric("Malicious Traffic", threats_found, delta_color="inverse")
    
    st.divider()
    
    # Show the Actionable Data
    if threats_found > 0:
        st.error(f"⚠️ {threats_found} potential cyber attacks detected in the logs!")
        st.write("### 🛑 Malicious Packet Locations")
        
        # Get the row numbers where an attack was detected. 
        # (We add 2 because Python starts counting at 0, and Row 1 in Excel is the header)
        malicious_indices = results_df[results_df['Threat_Detected'] == 1].index + 2
        
        # Create a scrollable box (400 pixels high) so thousands of alerts don't crash the page
        with st.container(height=400):
            for row_num in malicious_indices:
                # The :red[] tag is Streamlit's built-in way to color text!
                st.markdown(f":red[**🚨 WARNING: Malicious traffic detected on Row {row_num}**]")
                
    else:
        st.success("✅ All network traffic appears normal. No threats detected in this batch.")