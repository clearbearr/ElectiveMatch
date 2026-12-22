
import pandas as pd


data = pd.read_csv("data/survey_responses.csv", encoding="cp1252")


print("ELECTIVEMATCH SURVEY DATA")
print("-------------------------")

print("Number of responses:", len(data))
print("Number of questions:", len(data.columns))

print("\nColumn names:")
print(data.columns.tolist())

print("\nFirst 5 responses:")
print(data.head())

print("\nMissing values in each column:")
print(data.isnull().sum())

print("\nDATA TYPES:")
print(data.dtypes)

print("\nCOURSE RATING SUMMARY:")
print(data.iloc[:, 4:17].head(10))