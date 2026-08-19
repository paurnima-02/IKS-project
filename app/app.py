import sys
from pathlib import Path
import joblib
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "app"))
from recommendation_engine import METHOD_INFO, recommend, explain

MODEL_PATH = ROOT / "models" / "iks_recommendation_model.pkl"

st.set_page_config(
    page_title="IKS Water Conservation AI",
    page_icon="💧",
    layout="wide"
)

st.title("🇮🇳 IKS Water Conservation Recommendation System")
st.caption("A decision-support prototype inspired by traditional Indian water-management knowledge.")

with st.sidebar:
    st.header("About the Project")
    st.write(
        "This application combines an explainable IKS rule layer with a "
        "machine-learning model trained to learn those domain-informed recommendations."
    )
    st.info(
        "The original Recommended_System field in the supplied dataset is retained "
        "for reference. It is not treated as ground-truth because exploratory analysis "
        "showed weak predictive relationship with the environmental variables."
    )

tab1, tab2, tab3 = st.tabs(["🤖 Recommendation", "🇮🇳 IKS Knowledge", "📊 Model"])

with tab1:
    st.subheader("Enter Environmental Conditions")

    c1, c2 = st.columns(2)
    with c1:
        state = st.selectbox("State", [
            "Tamil Nadu", "Bihar", "Rajasthan", "Karnataka",
            "Madhya Pradesh", "Odisha", "Gujarat", "Maharashtra"
        ])
        rainfall = st.number_input("Annual Rainfall (mm)", 100, 4000, 900, 10)
        soil = st.selectbox("Soil Type", ["Red", "Alluvial", "Laterite", "Black", "Sandy"])
        terrain = st.selectbox("Terrain", ["Plateau", "Coastal", "Plain", "Hill"])
        water_table = st.number_input("Water Table Depth (m)", 1.0, 80.0, 20.0, 0.1)

    with c2:
        population = st.number_input("Population Density", 50, 6000, 1500, 50)
        agri = st.slider("Agricultural Land (%)", 0, 100, 50)
        ancient = st.selectbox("Existing Traditional System", list(METHOD_INFO.keys()))
        storage = st.number_input("Storage Capacity (ML)", 0, 600, 200, 1)
        maintenance = st.slider("Maintenance Score", 1, 10, 5)
        water_saved = st.number_input("Annual Water Saved (ML)", 0, 600, 200, 1)
        scarcity = st.selectbox("Water Scarcity Level", ["Low", "Medium", "High"])

    row = {
        "State": state,
        "Annual_Rainfall_mm": rainfall,
        "Soil_Type": soil,
        "Terrain": terrain,
        "Water_Table_Depth_m": water_table,
        "Population_Density": population,
        "Agricultural_Land_Percent": agri,
        "Ancient_Water_System": ancient,
        "Storage_Capacity_ML": storage,
        "Maintenance_Score": maintenance,
        "Annual_Water_Saved_ML": water_saved,
        "Water_Scarcity_Level": scarcity,
    }

    if st.button("🔍 Recommend Traditional System", type="primary"):
        method, ranking = recommend(row)
        info = explain(method)

        st.success(f"Recommended System: **{method}**")
        st.subheader("Why this method?")
        st.write(info["description"])

        st.write("**Region/Context:**", info["region"])
        st.write("**Potential benefits:**")
        for b in info["benefits"]:
            st.write("✓", b)

        st.subheader("Recommendation ranking")
        chart_df = pd.DataFrame(ranking, columns=["System", "Score"]).set_index("System")
        st.bar_chart(chart_df)

with tab2:
    st.subheader("Traditional Indian Water Systems")
    for method, info in METHOD_INFO.items():
        with st.expander(method):
            st.write(info["description"])
            st.write("**Region/Context:**", info["region"])
            st.write("**Benefits:**")
            for b in info["benefits"]:
                st.write("✓", b)

with tab3:
    st.subheader("Machine Learning Component")
    if MODEL_PATH.exists():
        st.success("Trained Random Forest model is available.")
        st.write("The model is trained on domain-informed labels generated from the IKS rule layer.")
        st.write("This design is intentional because the supplied `Recommended_System` field does not show a strong relationship with the environmental features.")
    else:
        st.warning("Model not found. Run `python notebooks/train_model.py` first.")
