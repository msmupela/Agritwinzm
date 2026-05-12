import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(page_title="AgriTwin-ZM", page_icon="🌱", layout="wide")

# --- CUSTOM CSS FOR BRANDING ---
st.markdown("""
    <style>
    .main { background-color: #0e1117; color: white; }
    .stButton>button { background-color: #2e7d32; color: white; border-radius: 10px; width: 100%; }
    </style>
    """, unsafe_allow_html=True)

st.title("AGRI-TWINZM")
st.subheader("Sophisticated Agricultural Simulator")

# --- SIDEBAR INPUTS ---
st.sidebar.header("Simulation Settings")
crop_type = st.sidebar.selectbox("Select Crop", ["Maize", "Tomato"])
production = st.sidebar.number_input("Production (Tons/Crates)", value=1000)
demand = st.sidebar.number_input("Demand (Tons/Crates)", value=500)
moisture = st.sidebar.slider("Moisture Level (%)", 10.0, 25.0, 13.0)
time_stored = st.sidebar.number_input("Time Stored (Months/Days)", value=1)


# --- GAUGE CHART FUNCTION ---
def draw_gauge(value):
    fig, ax = plt.subplots(figsize=(6, 3), subplot_kw={'projection': 'polar'})
    ax.set_facecolor('#0e1117')
    fig.patch.set_facecolor('#0e1117')

    # Gauge math
    deg = np.linspace(np.pi, 0, 100)
    colors = ["#ff4b4b", "#ffa500", "#2e7d32"]  # Red, Orange, Green

    # Create the color arcs
    for i, col in enumerate(colors):
        start = np.pi - (i * (np.pi / 3))
        end = np.pi - ((i + 1) * (np.pi / 3))
        ax.fill_between(np.linspace(start, end, 50), 0, 1, color=col, alpha=0.3)

    # The needle
    needle_pos = np.pi - (value / 100 * np.pi)
    ax.annotate('', xy=(needle_pos, 0.8), xytext=(0, 0),
                arrowprops=dict(arrowstyle='wedge', color='white', lw=2))

    ax.text(0, 0, f"{int(value)}%", ha='center', va='center', color='white', fontsize=20, fontweight='bold')
    ax.set_axis_off()
    return fig


# --- EXECUTION ---
if st.sidebar.button("RUN SIMULATION"):
    col1, col2 = st.columns([1, 1])

    # Simple Logic (based on your system)
    loss_rate = 0.03 if crop_type == "Maize" else 0.15
    nutrient_decay = 0.05 if crop_type == "Maize" else 0.10

    remaining = production * ((1 - loss_rate) ** time_stored)
    retention = max(0, 100 - (time_stored * nutrient_decay * 100))

    with col1:
        st.write("### Live Loss & Spoilage Log")
        st.info(f"Total Remaining: {remaining:.2f} {crop_type}")
        st.warning(f"Storage Risk: {'High' if moisture > 14 else 'Safe'}")

    with col2:
        st.write("### Nutritional Retention")
        st.pyplot(draw_gauge(retention))