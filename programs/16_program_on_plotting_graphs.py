"""
Plotting graphs using seaborn and matplotlib
https://pypi.org/project/seaborn/
https://pypi.org/project/matplotlib/
"""
print("Get data from my_expenses.xlsx")
print("-"*20)
# ---------------

import pandas as pd
my_expenses_df = pd.read_excel("my_expenses.xlsx")
print(my_expenses_df)

print("#"*40, end="\n\n")
###########################

print("Graph-1: Plotting graph Using seaborn")
print("-"*20)
# ---------------

import matplotlib.pyplot as plt

plt.title("Graph-1: Plotting graph Using seaborn")
import seaborn as sns
sns.lineplot(data=my_expenses_df, x="Month", y="Amount Spent")
plt.show()

print("#"*40, end="\n\n")
###########################

print("Graph-2: Plotting graph Using seaborn")
print("-"*20)
# ---------------

import matplotlib.pyplot as plt

plt.title("Graph-2: Plotting graph Using seaborn")
import seaborn as sns
sns.barplot(data=my_expenses_df, x="Month", y="Amount Spent")
plt.show()

print("#"*40, end="\n\n")
###########################

print("Graph-3: Plotting graph Using MatPlotLib")
print("-"*20)
# ---------------

import matplotlib.pyplot as plt
plt.title("Graph-3: Plotting graph Using MatPlotLib")
plt.bar(my_expenses_df["Month"], my_expenses_df["Amount Spent"])
plt.show()

print("#"*40, end="\n\n")
###########################