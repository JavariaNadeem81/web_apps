import os
import webbrowser
import pandas as pd
import plotly.express as px
import plotly.io as pio

def build_standalone_html_dashboard():
    # ==========================================
    # 1. DATA PIPELINE & CLEANING
    # ==========================================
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
    
    # Standardizing categorical typos
    typo_mapper = {"Ongoging": "Ongoing", "Completetion": "Completed", "Compeletion": "Completed"}
    df["Status"] = df["Status"].replace(typo_mapper)
    
    # Calculate high-level KPIs
    total_projects = df.shape[0]
    avg_rating = round(df["Rating"].mean(), 1)
    unique_categories = df["Category"].nunique()

    # Data transformation for discrete technology metrics
    df_skills = df.copy()
    df_skills["Skill_Used"] = df_skills["Skill_Used"].str.split(",")
    df_skills = df_skills.explode("Skill_Used")
    df_skills["Skill_Used"] = df_skills["Skill_Used"].str.strip()
    skill_counts = df_skills["Skill_Used"].value_counts().reset_index()
    skill_counts.columns = ["Skill", "Usage_Count"]

    # ==========================================
    # 2. VISUALIZATION GENERATION (PLOTLY)
    # ==========================================
    # Chart A: Horizontal Bar Chart for Tech Usage
    fig_bar = px.bar(
        skill_counts, x="Usage_Count", y="Skill", orientation='h',
        text="Usage_Count", color="Usage_Count", color_continuous_scale="Blues",
        template="plotly_dark", labels={"Usage_Count": "Projects Count"}
    )
    fig_bar.update_layout(
        margin=dict(l=20, r=20, t=20, b=20),
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
        coloraxis_showscale=False, yaxis={'categoryorder':'total ascending'}
    )
    fig_bar.update_traces(textposition="outside")

    # Chart B: Donut Chart for Functional Categories
    category_counts = df["Category"].value_counts().reset_index()
    category_counts.columns = ["Category", "Count"]
    fig_donut = px.pie(
        category_counts, values="Count", names="Category", hole=0.4,
        color_discrete_sequence=px.colors.qualitative.Pastel, template="plotly_dark"
    )
    fig_donut.update_layout(margin=dict(l=20, r=20, t=20, b=20), paper_bgcolor='rgba(0,0,0,0)')

    # Convert complex Plotly objects into raw HTML component strings
    div_bar = pio.to_html(fig_bar, full_html=False, include_plotlyjs='cdn', config={'displayModeBar': False})
    div_donut = pio.to_html(fig_donut, full_html=False, include_plotlyjs='cdn', config={'displayModeBar': False})

    # Generate interactive datatable rows
    table_rows = "".join([
        f"<tr><td>{r['ProjectID']}</td><td>{r['Project_Name']}</td><td>{r['Skill_Used']}</td><td><span class='status-{r['Status'].lower()}'>{r['Status']}</span></td><td>⭐ {r['Rating']}</td><td>{r['Category']}</td></tr>"
        for _, r in df.iterrows()
    ])

    # ==========================================
    # 3. HTML/CSS MASTER TEMPLATE
    # ==========================================
    html_template = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Portfolio Analytics Dashboard</title>
        <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&display=swap" rel="stylesheet">
        <style>
            * {{ box-sizing: border-box; margin: 0; padding: 0; }}
            body {{ font-family: 'Poppins', sans-serif; background-color: #0f172a; color: #e2e8f0; padding: 30px; }}
            .container {{ max-width: 1400px; margin: 0 auto; }}
            header {{ margin-bottom: 30px; border-bottom: 1px solid #334155; padding-bottom: 20px; }}
            header h1 {{ font-size: 32px; color: #38bdf8; }}
            header p {{ color: #94a3b8; font-size: 14px; margin-top: 5px; }}
            
            /* KPI Grid Layout */
            .kpi-grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; margin-bottom: 30px; }}
            .kpi-card {{ background-color: #1e293b; padding: 25px; border-radius: 12px; border: 1px solid #334155; text-align: center; }}
            .kpi-card h3 {{ font-size: 14px; text-transform: uppercase; color: #94a3b8; letter-spacing: 1px; }}
            .kpi-card .value {{ font-size: 42px; font-weight: 700; color: #38bdf8; margin-top: 10px; }}
            
            /* Charts Grid Layout */
            .charts-grid {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 20px; margin-bottom: 30px; }}
            .chart-box {{ background-color: #1e293b; pading: 20px; border-radius: 12px; border: 1px solid #334155; padding: 20px; }}
            .chart-box h2 {{ font-size: 18px; margin-bottom: 15px; color: #f8fafc; border-left: 4px solid #38bdf8; padding-left: 10px; }}
            
            /* Datatable Styling */
            .table-box {{ background-color: #1e293b; border-radius: 12px; border: 1px solid #334155; padding: 20px; overflow-x: auto; }}
            .table-box h2 {{ font-size: 18px; margin-bottom: 15px; color: #f8fafc; border-left: 4px solid #38bdf8; padding-left: 10px; }}
            table {{ width: 100%; border-collapse: collapse; text-align: left; }}
            th {{ background-color: #0f172a; padding: 12px; font-size: 14px; color: #94a3b8; }}
            td {{ padding: 14px 12px; border-bottom: 1px solid #334155; font-size: 14px; color: #cbd5e1; }}
            tr:hover {{ background-color: #1e293b; }}
            .status-completed {{ background-color: #065f46; color: #34d399; padding: 4px 8px; border-radius: 6px; font-size: 12px; }}
            .status-ongoing {{ background-color: #854d0e; color: #fde047; padding: 4px 8px; border-radius: 6px; font-size: 12px; }}
        </style>
    </head>
    <body>
        <div class="container">
            <header>
                <h1>📊 Portfolio Analytics Dashboard</h1>
                <p>Generated dynamically via Python & Plotly Engine | Standalone Performance Report</p>
            </header>
            
            <div class="kpi-grid">
                <div class="kpi-card"><h3>Total Projects</h3><div class="value">{total_projects}</div></div>
                <div class="kpi-card"><h3>Average Rating</h3><div class="value">{avg_rating} / 5.0</div></div>
                <div class="kpi-card"><h3>Unique Categories</h3><div class="value">{unique_categories}</div></div>
            </div>
            
            <div class="charts-grid">
                <div class="chart-box"><h2>💡 Technology Usage Frequency</h2>{div_bar}</div>
                <div class="chart-box"><h2>📂 Project Category Distribution</h2>{div_donut}</div>
            </div>
            
            <div class="table-box">
                <h2>👁️ Cleaned Portfolio Master Dataset</h2>
                <table>
                    <thead>
                        <tr>
                            <th>Project ID</th>
                            <th>Project Name</th>
                            <th>Skills Used</th>
                            <th>Status</th>
                            <th>Rating</th>
                            <th>Category</th>
                        </tr>
                    </thead>
                    <tbody>
                        {table_rows}
                    </tbody>
                </table>
            </div>
        </div>
    </body>
    </html>
    """
    
    # Save compilation to static HTML file
    output_filename = "portfolio_dashboard.html"
    with open(output_filename, "w", encoding="utf-8") as f:
        f.write(html_template)
    
    # Trigger system default browser to launch file offline
    print(f"[SUCCESS] Dashboard baked successfully! Opening {output_filename}...")
    webbrowser.open('file://' + os.path.realpath(output_filename))

if __name__ == "__main__":
    build_standalone_html_dashboard()