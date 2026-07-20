import numpy as np
import pandas as pd
import seaborn as sb
import statistics as stats
result=pd.read_csv("Bestsellers with categories.csv")
print(result.head())
print(result.info())
print(result.dtypes)
print(result.isnull().sum())
mean_price=np.mean(result["Price"])
print(f"The mean of the given temperatures are {mean_price}")
Price_varience=np.var(result["Price"])
print(Price_varience)
Price_standarddevitation=np.std(result["Price"])
print(Price_standarddevitation)
