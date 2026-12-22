import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("codon_mutation/mutations.csv")
data = df[df["type of mutation"] == "non-synonymous"]
new_data = data.groupby(["position of mutation", "grantham distance"]).size().reset_index(name = "count")
new_data["grantham distance"] = new_data["grantham distance"].astype(int)
sns.boxplot(data = new_data,
            x = "position of mutation",
            y = "grantham distance",
            hue = "position of mutation",
            legend = True
            )
print("Mean data:", new_data.groupby("position of mutation")["grantham distance"].mean())
print("Median data:", new_data.groupby("position of mutation")["grantham distance"].median())
print("Value counts:", new_data.value_counts())
