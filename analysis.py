import pandas as pd

# Load dataset
df = pd.read_csv("data.csv")

print("Student Marks Data:\n")
print(df)

# Calculate average marks
df["Average"] = (df["Math"] + df["Science"] + df["English"]) / 3

print("\nAverage Marks:\n")
print(df[["Name", "Average"]])

# Find topper
topper = df.loc[df["Average"].idxmax()]

print("\nTopper Student:")
print(topper["Name"])

print("\nHighest Average Marks:")
print(round(topper["Average"], 2))