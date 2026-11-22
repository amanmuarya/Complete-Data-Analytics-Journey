import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt 
import seaborn as sns 

df = pd.read_csv('gurugram.csv')


"""
print(df.head())
print(df.columns.tolist()) 
print(df.info)"""


df = df.drop_duplicates()

# data cleaning 

df.columns = df.columns.str.strip().str.lower().str.removeprefix(' ').str.replace(' ', '_').str.replace('(', '').str.replace(')', '')   
df = df.drop_duplicates()

"""print(df.head())
"""

#numarical data cleaining

df["price"] = df["price"].astype(str).str.replace(",", "").astype(int)
df["area"] = df["area"].astype(str).str.replace(",", "").astype(int)
df["rate_per_sqft"] = df["rate_per_sqft"].astype(str).str.replace(",", "").astype(int)

# categorical data cleaning 

df["status"] = df["status"].str.strip().str.lower()
df["rera_approval"] = df["rera_approval"].str.strip().str.lower()
df["flat_type"] = df["flat_type"].str.strip().str.lower()

df = df.drop_duplicates()

# print(df.head())



# questin no.  1 

constlint_data = df.loc[df['price'].idxmax()]
# print(constlint_data)


# Question 2: Which locality has the highest average price?

highest_average = df.groupby("locality")["price"].mean().sort_values(ascending=False)

# print(highest_average.head(1))



# Question 4: Ready-to-move vs Under-construction pricing
undre_princing = df.groupby("status")["price"].median()
# print(undre_princing)


# Question 5: Does RERA approval affect pricing?
princing_affect = df.groupby("rera_approval")["price"].median()
print(princing_affect)


# Question 6: How does area impact price?

impact_price = sns.scatterplot(x="area", y="price", data=df)
# plt.show()


# Question 7: Which BHK configuration is most expensive?

mont_expenxive = df.groupby("bhk_count")["price"].mean()
# print(mont_expenxive)


# Question 8: Which property type is the costliest?

costlist = df.groupby("flat_type")["price"].mean()
# print(costlist)


# Question 9: Do certain builders price higher?

price_builders = df.groupby("company_name")["price"].mean().sort_values(ascending=False)
# print(price_builders.head())



# Question 10: Are larger homes more expensive per sqft?
expensive_per_sqft = sns.scatterplot(x="area", y="rate_per_sqft", data=df)
# plt.show()