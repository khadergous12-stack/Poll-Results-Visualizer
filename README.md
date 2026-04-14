# 📊 Poll Results Visualizer

An advanced data analysis and visualization system built using Python and Streamlit to analyze poll data, generate insights, and create automated reports.

---

## 🚀 Features

* Interactive dashboard using Streamlit
* Data cleaning and preprocessing pipeline
* Multiple visualizations:

  * Tool Usage (Bar Chart)
  * Satisfaction Distribution (Heatmap)
  * Responses Over Time (Trend Line)
  * Satisfaction by Tool (Boxplot)
  * Feedback Insights (WordCloud + Pie Chart)
* Automatic graph generation and saving in `outputs/` folder
* One-click PDF report generation
* Clean and user-friendly interface

---

## 🛠️ Tech Stack

* Python
* Pandas, NumPy
* Matplotlib, Seaborn
* Plotly
* Streamlit
* WordCloud
* ReportLab

---

## 📂 Dataset

The dataset contains poll responses with the following fields:

* Timestamp
* Age Group
* Gender
* Preferred Tool
* Satisfaction (1–5)
* Feedback

---

## ⚙️ How to Run the Project

### Step 1: Install Dependencies

pip install -r requirements.txt

---

### Step 2: Run Data Processing

python main.py

This step will:

* Clean the dataset
* Generate visualizations
* Save graphs into the `outputs/` folder

---

### Step 3: Run Dashboard

streamlit run app.py

---

## 📊 Outputs

* Graph images → `outputs/` folder
* Final PDF report → generated from dashboard

---

## 📑 Report Includes

* Summary (Total Responses, Average Rating, Top Tool)
* Tool Usage Analysis
* Satisfaction Distribution
* Trend Analysis
* Feedback Insights
* Visual charts

---

## 🎯 Project Objective

To analyze poll data and extract meaningful insights using data visualization techniques and present them through an interactive dashboard and automated report generation system.

---

## 🔮 Future Enhancements

* Real-time data integration
* Advanced sentiment analysis using NLP
* Machine learning-based predictions
* Deployment as a web application

---

## 👨‍💻 Author

Khader Gouse

---

## ⭐ If you like this project, give it a star!
