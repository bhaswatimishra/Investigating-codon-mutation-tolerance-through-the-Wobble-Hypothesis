import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("codon_mutation/mutations.csv")
data = df.groupby(["position of mutation", "type of mutation"]).size().reset_index(name = "count")
new_data = pd.DataFrame(data)
sns.barplot(data = data,
             x = "position of mutation",
             y = "count",
             hue = "type of mutation",
             legend = True)
plt.show()
