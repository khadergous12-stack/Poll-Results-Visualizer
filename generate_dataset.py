import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Timestamp": pd.date_range("2024-01-01", periods=10000, freq="min"),
    "Age Group": np.random.choice(["18-24","25-34","35-44","45+"], 10000),
    "Gender": np.random.choice(["Male","Female","Other"], 10000),
    "Preferred Tool": np.random.choice(["Python","R","Excel","Power BI","Tableau"], 10000),
    "Satisfaction (1-5)": np.random.randint(1,6,10000),
    "Feedback": np.random.choice(["Great","Good","Average","Bad","Excellent"], 10000)
})

df.to_csv("poll_data.csv", index=False)
print("DONE ✅")