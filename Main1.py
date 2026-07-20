import numpy as np
import pandas as pd
import seaborn as sb
import statistics as stats
import matplotlib.pyplot as plt
result=pd.read_csv("Bestsellers with categories.csv")
print(result.head())
print(result.info())
print(result.dtypes)
print(result.isnull().sum())
plt.hist(result["Year"])


plt.xlabel("Year")
plt.ylabel("Count of Books")
plt.show()


plt.hist(result["Price"])
plt.xlabel("Price")
plt.ylabel("count of Price")
plt.show()
print(result["Year"].unique())
bintime=np.arange(80,230,10)
plt.hist(result["Year"],edgecolor="Black",color="g",bins=bintime)
plt.show()
