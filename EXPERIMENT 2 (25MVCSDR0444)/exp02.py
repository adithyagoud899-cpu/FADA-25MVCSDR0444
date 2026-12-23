import time
import numpy as np
import pandas as pd

# Step 1: Load the Titanic dataset
url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df = pd.read_csv(url)
print("Step 1: Load the data")
print("Rows and columns:", df.shape)
print(df[["PassengerId", "Sex", "Age", "Pclass", "Fare", "Survived"]].head())

# Step 2: Check missing values
print()
print("Step 2: Missing values")
print(df.isnull().sum())

# Step 3: Clean the data
df["Age"] = df["Age"].fillna(df["Age"].mean())  # fill with mean
df["Embarked"] = df["Embarked"].fillna("S")  # fill with "S"
df = df.drop(columns=["Cabin"])  # too many missing
df = df.drop_duplicates()  # remove duplicates
print()
print("Step 3: After cleaning")
print("Total missing values:", df.isnull().sum().sum())
print("Rows and columns:", df.shape)

# Step 4: Filter the data
print()
print("Step 4: Filter - female passengers who survived")
females = df[(df["Sex"] == "female") & (df["Survived"] == 1)]
print("Count:", len(females))
print(females[["PassengerId", "Age", "Pclass"]].head(3))

# Step 5: Sort the data
print()
print("Step 5: Sort - top 5 highest fares")
top_fares = df.sort_values("Fare", ascending=False).head(5)
print(top_fares[["PassengerId", "Pclass", "Fare"]])

# Step 6: Group and aggregate
print()
print("Step 6: Group - survival rate by Sex")
print(df.groupby("Sex")["Survived"].mean().round(2))
print()
print("Average age and fare by Pclass")
print(df.groupby("Pclass")[["Age", "Fare"]].mean().round(2))

# Step 7: NumPy vs Python loop (sum of squares of 1 million numbers)
print()
print("Step 7: NumPy vs Python loop")
numbers = list(range(1000000))
array = np.arange(1000000)

start = time.time()
total = 0
for n in numbers:
    total = total + n * n
loop_time = time.time() - start

start = time.time()
numpy_total = np.sum(array * array)
numpy_time = time.time() - start

print("Loop result :", total, "| time:", round(loop_time, 4), "sec")
print("NumPy result:", numpy_total, "| time:", round(numpy_time, 4), "sec")
print("NumPy is about", round(loop_time / numpy_time), "times faster")
