import streamlit as st
import pandas as pd
import plotly.express as px

# Advanced styling and web page configuration
st.set_page_config(page_title="Portfolio Dashboard", layout="wide", page_icon="📊")

# ==========================================
# HEADER SECTION
# ==========================================
st.title("📊 Portfolio Analytics Dashboard (Python Version)")
st.markdown("An advanced, interactive performance and skill mapping dashboard built with Streamlit and Plotly.")
st.markdown("---")

# ==========================================
# DATA PIPELINE & CLEANING (POWER QUERY EQUIVALENT)
# ==========================================
@st.cache_data
def get_and_clean_portfolio_data():
    # Raw dataset replicating the exact portfolio structure with typos
    raw_data = {
        "ProjectID": [f"P{i:03d}" for i in range(1, 11)],
        "Project_Name": [
            "Sales Dashboard", "Customer Churn Tracker", "Supply Chain Analytics", 
            "HR Insights Portal", "Financial Forecasting", "Market Basket Analysis", 
            "Sentiment Engine", "Inventory Optimizer", "Web Scraper Bot", "Healthcare Dashboard"
        ],
        "Skill_Used": [
            "Excel, SQL, Power BI", "Python, Machine Learning", "SQL, Tableau", 
            "Power BI, Excel", "Python, Pandas, Plotly", "Python, SQL, Machine Learning", 
            "Python, NLP", "SQL, Excel", "Python", "Tableau, SQL"
        ],
        "Status": ["Completetion", "Ongoging", "Completed", "Compeletion", "Completed", "Ongoging", "Completed", "Completed", "Completed", "Ongoging"],
        "Rating": [4.5, 4.0, 4.8, 4.2, 5.0, 4.1, 4.7, 4.3, 4.6, 4.9],
        "Category": ["Data Analysis", "ML & BI", "Data Analysis", "Virtualization", "ML & BI", "ML & BI", "ML & BI", "Data Analysis", "Data Engineering", "Virtualization"]
    }
    df = pd.DataFrame(raw_data)
    
    # Data Cleaning: Mapping and replacing structural text errors/typos
    typo_mapper = {
        "Ongoging": "Ongoing", 
        "Completetion": "Completed", 
        "Compeletion": "Completed"
    }
    df["Status"] = df["Status"].replace(typo_mapper)
    
    return df

# Executing the clean data pipeline
df_cleaned = get_and_clean_portfolio_data()

# ==========================================
# KPI METRICS SECTION (CARD VISUALS)
# ==========================================
col1, col2, col3 = st.columns(3)

with col1:
    total_projects = df_cleaned.shape[0]
    st.metric(label="Total Projects", value=total_projects)

with col2:
    avg_rating = round(df_cleaned["Rating"].mean(), 1)
    st.metric(label="Average Rating", value=f"{avg_rating} / 5.0")

with col3:
    unique_categories = df_cleaned["Category"].nunique()
    st.metric(label="Unique Categories", value=unique_categories)

st.markdown("---")

# ==========================================
# ADVANCED DATA TRANSFORMATION FOR SKILLS
# ==========================================
# Splitting comma-separated strings into lists, exploding into rows, and stripping whitespace
df_skills = df_cleaned.copy()
df_skills["Skill_Used"] = df_skills["Skill_Used"].str.split(",")
df_skills = df_skills.explode("Skill_Used")
df_skills["Skill_Used"] = df_skills["Skill_Used"].str.strip()

# Aggregating frequency counts for individual technical skills
skill_counts = df_skills["Skill_Used"].value_counts().reset_index()
skill_counts.columns = ["Skill", "Usage_Count"]

# ==========================================
# VISUALIZATION WORKSPACE (CHARTS)
# ==========================================
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.subheader("💡 Technology Usage Frequency")
    # Horizontal bar chart mirroring the technical breakdown
    fig_bar = px.bar(
        skill_counts,
        x="Usage_Count",
        y="Skill",
        orientation='h',
        text="Usage_Count",
        color="Usage_Count",
        color_continuous_scale="Blues",
        labels={"Usage_Count": "Projects Count", "Skill": "Technical Skill"},
        template="plotly_dark"
    )
    fig_bar.update_layout(showlegend=False, coloraxis_showscale=False, yaxis={'categoryorder':'total ascending'})
    fig_bar.update_traces(textposition="outside")
    st.plotly_chart(fig_bar, use_container_width=True)

with chart_col2:
    st.subheader("📂 Project Category Distribution")
    # Aggregating categorical proportions for donut chart visualization
    category_counts = df_cleaned["Category"].value_counts().reset_index()
    category_counts.columns = ["Category", "Count"]
    
    fig_donut = px.pie(
        category_counts,
        values="Count",
        names="Category",
        hole=0.4,
        color_discrete_sequence=px.colors.qualitative.Pastel,
        template="plotly_dark"
    )
    st.plotly_chart(fig_donut, use_container_width=True)

st.markdown("---")

# ==========================================
# INTERACTIVE DATA MATRIX (RAW TABLE VIEW)
# ==========================================
st.subheader("👁️ Cleaned Portfolio Master Dataset")
# Slicer filter integration for interactivity
status_filter = st.multiselect("Filter by Project Status:", options=df_cleaned["Status"].unique(), default=df_cleaned["Status"].unique())
df_filtered = df_cleaned[df_cleaned["Status"].isin(status_filter)]

st.dataframe(df_filtered, use_container_width=True, hide_index=True)