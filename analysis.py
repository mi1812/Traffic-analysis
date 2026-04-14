import pandas as pd

data = pd.read_csv("traffic.csv")

print("Peak Traffic:", data["Vehicles"].max())
print("Average Traffic:", data["Vehicles"].mean())