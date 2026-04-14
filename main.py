import pandas as pd
import plotly.express as px
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import os

# -----------------------------
# CREATE OUTPUT FOLDER
# -----------------------------
os.makedirs("outputs", exist_ok=True)

# -----------------------------
# LOAD DATA
# -----------------------------
df = pd.read_csv("poll_data.csv")

# -----------------------------
# CLEANING
# -----------------------------
df = df.drop_duplicates()
df = df.dropna(subset=['Preferred Tool', 'Satisfaction (1-5)'])

df['Preferred Tool'] = df['Preferred Tool'].str.strip().str.title()
df['Satisfaction (1-5)'] = pd.to_numeric(df['Satisfaction (1-5)'])
df['Timestamp'] = pd.to_datetime(df['Timestamp'])

df['Date'] = df['Timestamp'].dt.date

# Save cleaned dataset
df.to_csv("cleaned_poll_data.csv", index=False)

# -----------------------------
# IMPORTANT: INSTALL KALEIDO
# -----------------------------
# pip install kaleido

# -----------------------------
# 1. TOOL USAGE
# -----------------------------
tool_counts = df['Preferred Tool'].value_counts().reset_index()
tool_counts.columns = ['Tool', 'Count']

fig_bar = px.bar(
    tool_counts,
    x="Tool",
    y="Count",
    color="Tool",
    template="plotly_dark",
    title="Tool Usage"
)

fig_bar.write_image("outputs/tool_usage.png")

# -----------------------------
# 2. SATISFACTION HEATMAP
# -----------------------------
pivot = pd.crosstab(df["Preferred Tool"], df["Satisfaction (1-5)"])

fig_heat = px.imshow(
    pivot,
    text_auto=True,
    aspect="auto",
    color_continuous_scale="Blues",
    title="Satisfaction Distribution"
)

fig_heat.update_layout(template="plotly_dark")

fig_heat.write_image("outputs/satisfaction_heatmap.png")

# -----------------------------
# 3. RESPONSES TREND
# -----------------------------
daily = df.groupby("Date").size().reset_index(name="Count")

fig_line = px.line(
    daily,
    x="Date",
    y="Count",
    markers=True,
    title="Responses Over Time"
)

fig_line.write_image("outputs/trend.png")

# -----------------------------
# 4. BOXPLOT
# -----------------------------
fig_box = px.box(
    df,
    x="Preferred Tool",
    y="Satisfaction (1-5)",
    color="Preferred Tool",
    title="Satisfaction by Tool"
)

fig_box.write_image("outputs/boxplot.png")

# -----------------------------
# 5. WORDCLOUD (FIXED CLEAN)
# -----------------------------
feedback = df["Feedback"].astype(str).str.lower()

wc = WordCloud(
    width=800,
    height=400,
    background_color="black",
    max_words=5,
    relative_scaling=0.3,
    collocations=False,
    min_font_size=12,
    max_font_size=60
).generate(" ".join(feedback))

plt.figure(figsize=(10,5))
plt.imshow(wc)
plt.axis("off")
plt.savefig("outputs/wordcloud.png")
plt.close()

# -----------------------------
# 6. FEEDBACK PIE
# -----------------------------
feedback_counts = df['Feedback'].value_counts().reset_index()
feedback_counts.columns = ["Feedback", "Count"]

fig_pie = px.pie(
    feedback_counts,
    names="Feedback",
    values="Count",
    hole=0.4,
    template="plotly_dark"
)

fig_pie.write_image("outputs/feedback_pie.png")

# -----------------------------
# DONE
# -----------------------------
print("✅ All graphs automatically saved in /outputs folder")