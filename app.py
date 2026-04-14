import streamlit as st
import pandas as pd
import plotly.express as px
from wordcloud import WordCloud
import matplotlib.pyplot as plt
from collections import Counter
import os
import zipfile

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(page_title="Poll Dashboard", layout="wide")

# -----------------------------
# UI STYLE
# -----------------------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
    color: white;
}
.block-container {
    padding: 2rem;
}
h1, h2, h3 {
    color: white;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# LOAD DATA
# -----------------------------
df = pd.read_csv("cleaned_poll_data.csv")
df["Date"] = pd.to_datetime(df["Timestamp"]).dt.date

# -----------------------------
# HEADER
# -----------------------------
st.title("📊 Poll Results Dashboard")

# -----------------------------
# SIDEBAR FILTERS
# -----------------------------
st.sidebar.header("🔍 Filters")

tools = st.sidebar.multiselect(
    "Tools",
    df["Preferred Tool"].unique(),
    default=df["Preferred Tool"].unique()
)

genders = st.sidebar.multiselect(
    "Gender",
    df["Gender"].unique(),
    default=df["Gender"].unique()
)

filtered = df[
    (df["Preferred Tool"].isin(tools)) &
    (df["Gender"].isin(genders))
]

# -----------------------------
# KPI SECTION
# -----------------------------
col1, col2, col3 = st.columns(3)

col1.metric("Total Responses", len(filtered))
col2.metric("Avg Rating", round(filtered["Satisfaction (1-5)"].mean(), 2))
col3.metric("Top Tool", filtered["Preferred Tool"].mode()[0])

st.markdown("---")

# -----------------------------
# ROW 1
# -----------------------------
col1, col2 = st.columns(2)

# Tool Usage
with col1:
    tool_counts = filtered["Preferred Tool"].value_counts().reset_index()
    tool_counts.columns = ["Tool", "Count"]

    fig_bar = px.bar(
        tool_counts,
        x="Tool",
        y="Count",
        color="Tool",
        template="plotly_dark",
        title="Tool Usage"
    )
    st.plotly_chart(fig_bar, use_container_width=True)

# Satisfaction Heatmap
with col2:
    pivot = pd.crosstab(
        filtered["Preferred Tool"],
        filtered["Satisfaction (1-5)"]
    )

    fig_heat = px.imshow(
        pivot,
        text_auto=True,
        aspect="auto",
        color_continuous_scale="Blues",
        title="Satisfaction Distribution"
    )
    fig_heat.update_layout(template="plotly_dark")

    st.plotly_chart(fig_heat, use_container_width=True)

# -----------------------------
# ROW 2
# -----------------------------
col3, col4 = st.columns(2)

with col3:
    daily = filtered.groupby("Date").size().reset_index(name="Count")

    fig_line = px.line(
        daily,
        x="Date",
        y="Count",
        markers=True,
        title="Responses Over Time"
    )
    st.plotly_chart(fig_line, use_container_width=True)

with col4:
    fig_box = px.box(
        filtered,
        x="Preferred Tool",
        y="Satisfaction (1-5)",
        color="Preferred Tool",
        title="Satisfaction by Tool"
    )
    st.plotly_chart(fig_box, use_container_width=True)

# -----------------------------
# FEEDBACK
# -----------------------------
st.markdown("## 💬 Feedback Insights")

col5, col6 = st.columns(2)

# WordCloud (clean)
with col5:
    feedback = filtered["Feedback"].astype(str).str.lower()
    freq = Counter(feedback)

    wc = WordCloud(
        width=500,
        height=250,
        background_color="black",
        max_words=5,
        relative_scaling=0.3,
        collocations=False,
        min_font_size=12,
        max_font_size=60
    ).generate_from_frequencies(freq)

    fig_wc, ax = plt.subplots(figsize=(5,3))
    ax.imshow(wc)
    ax.axis("off")
    st.pyplot(fig_wc)

# Feedback Pie
with col6:
    feedback_counts = filtered["Feedback"].value_counts().reset_index()
    feedback_counts.columns = ["Feedback", "Count"]

    fig_pie = px.pie(
        feedback_counts,
        names="Feedback",
        values="Count",
        hole=0.4,
        template="plotly_dark"
    )
    fig_pie.update_traces(textinfo="percent+label")

    st.plotly_chart(fig_pie, use_container_width=True)

# -----------------------------
# DATA TABLE
# -----------------------------
st.markdown("## 📄 Data Preview")

if st.checkbox("Show Data"):
    st.dataframe(filtered)

# -----------------------------
# PERFECT PDF REPORT (FIXED LAYOUT)
# -----------------------------
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
import os

st.markdown("---")
st.markdown("## 📄 Final Report")

def generate_pdf():
    pdf_path = "outputs/poll_report.pdf"

    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=A4,
        rightMargin=30,
        leftMargin=30,
        topMargin=30,
        bottomMargin=30
    )

    styles = getSampleStyleSheet()
    content = []

    # ---------------- TITLE ----------------
    content.append(Paragraph("<b>Poll Results Analysis Report</b>", styles["Title"]))
    content.append(Spacer(1, 20))

    # ---------------- SUMMARY ----------------
    content.append(Paragraph("<b>Summary</b>", styles["Heading2"]))
    content.append(Spacer(1, 10))

    content.append(Paragraph(f"Total Responses: {len(filtered)}", styles["Normal"]))
    content.append(Paragraph(f"Average Rating: {round(filtered['Satisfaction (1-5)'].mean(), 2)}", styles["Normal"]))
    content.append(Paragraph(f"Top Tool: {filtered['Preferred Tool'].mode()[0]}", styles["Normal"]))

    content.append(Spacer(1, 20))

    # ---------------- CHARTS ----------------
    charts = [
        ("Tool Usage", "outputs/tool_usage.png"),
        ("Satisfaction Heatmap", "outputs/satisfaction_heatmap.png"),
        ("Responses Over Time", "outputs/trend.png"),
        ("Satisfaction by Tool", "outputs/boxplot.png"),
        ("WordCloud", "outputs/wordcloud.png"),
        ("Feedback Distribution", "outputs/feedback_pie.png"),
    ]

    for title, path in charts:
        if os.path.exists(path):

            img = Image(path)
            img.drawHeight = 220   # FIX HEIGHT
            img.drawWidth = 400    # FIX WIDTH (fits page)

            block = [
                Paragraph(f"<b>{title}</b>", styles["Heading3"]),
                Spacer(1, 8),
                img,
                Spacer(1, 20)
            ]

            # KEEP TOGETHER prevents title break
            content.append(KeepTogether(block))

    doc.build(content)

    return pdf_path


# -----------------------------
# DIRECT DOWNLOAD BUTTON
# -----------------------------
pdf_file = generate_pdf()

with open(pdf_file, "rb") as f:
    st.download_button(
        label="⬇️ Download Final Report",
        data=f,
        file_name="Poll_Report.pdf",
        mime="application/pdf"
    )