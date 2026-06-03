# 📊 Portfolio Analytics Dashboard: 1 Project, 3 Architectural Approaches

Welcome to the **Portfolio Analytics Dashboard** project. This repository showcases a comprehensive data analysis dashboard built as part of the Codiora Internship (Week 1 Task). 

The primary objective of this repository is to demonstrate how a single data analysis task can be architected and deployed using **three entirely different technical methodologies**, depending on production requirements, server availability, and stakeholder needs.

---

## 🎯 Why Build the Same Project in 3 Different Ways?

In production-level Data Science, there is no "one-size-fits-all" tool. Selecting the wrong tool can lead to unnecessary server costs, slow loading times, or configuration bottlenecks. By implementing this dashboard across three paradigms, this project highlights architectural trade-offs between **hosting complexity, interactivity, and rendering speed**.

### 📊 Comparative Analysis Matrix

| Feature / Metric | 🚀 Approach 1: Streamlit App | 🌐 Approach 2: Standalone HTML | 📓 Approach 3: Native Jupyter Subplots |
| :--- | :--- | :--- | :--- |
| **Backend Server** | Required (Python runtime active) | Zero (Static file, client-side) | Active Jupyter Core Kernel |
| **Interactivity** | Dynamic Filtering & Server Actions | Client-Side Interactive Plotly | Static Plot Images |
| **Deployment Effort**| Medium (Streamlit Community Cloud/Docker) | Extremely Low (Shareable via Link/Email) | Low (Best for internal peer review) |
| **Best Used For** | End-user BI Apps & Prototypes | Executive Reports & Zero-Host Portfolios | Exploratory Data Analysis (EDA) |

---

## 🛠️ Detailed Architectural Breakdown

### 🚀 1. Interactive Streamlit Web Application
* **Directory:** `1_Streamlit_App/`
* **Core Technology:** `Streamlit`, `Plotly Express`, `Pandas`
* **How it Works:** This approach launches a fully functional reactive web application. Whenever a user interacts with widgets, Streamlit reruns the Python script top-to-bottom to update charts dynamically.
* **Pros:** Highly scalable for complex user workflows; looks like a premium web app.
* **Cons:** Requires an active Python backend server running 24/7 to remain functional.

### 🌐 2. Standalone HTML/CSS Dashboard (Zero-Backend)
* **Directory:** `2_Standalone_HTML_Generator/`
* **Core Technology:** `Plotly HTML Compilation Engine`, `JinJa-style Grid Templates`
* **How it Works:** A standard Python script pre-calculates all data metrics and serializes interactive Plotly objects into raw dynamic HTML components embedded into a custom CSS layout grid.
* **Pros:** Complete freedom from servers. The resulting `.html` file is openable offline on any device, fully interactive, and 100% independent of Python environments.
* **Cons:** Cannot process real-time incoming dynamic user database queries post-generation.

### 📓 3. Native Jupyter Notebook Grid Compilation
* **Directory:** `3_Jupyter_Notebook_Native/`
* **Core Technology:** `Matplotlib Subplots Engine`, `Seaborn Data-Themes`
* **How it Works:** Uses standard scientific programming grid arrays (`plt.subplots(3,2)`) to compile metrics and categorical bar/pie counts into an inline graphical interface inside the environment flow.
* **Pros:** Instant rendering; perfect for internal presentations, standard EDA pipelines, and scientific research documentation.
* **Cons:** Charts are flat static images; users cannot hover over points to view exact data labels.

---

## 🚀 Quick Start Setup & Execution

### Running the Streamlit Web Application
```bash
cd 1_Streamlit_App
pip install -r requirements.txt
streamlit run Data_analysis_Dashboard_app.py