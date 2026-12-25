# Name : Alok Kumar
# ERP : RU-25-10143
# Min-Max Scaling and Standardization
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler

df = pd.DataFrame({"age": [18, 22, 25, 30, 40], "salary": [15000, 22000, 30000, 45000, 80000]})
print("Original:\n", df)
for name, scaler in [("Min-Max", MinMaxScaler()), ("Standardized", StandardScaler())]:
    out = pd.DataFrame(scaler.fit_transform(df), columns=df.columns)
    print(f"\n{name}:\n", out.round(3))
