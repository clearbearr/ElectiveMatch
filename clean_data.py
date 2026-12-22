
import pandas as pd


data = pd.read_csv(
    "data/survey_responses.csv",
    encoding="cp1252"
)

course_columns = [
    "Machine Learning",
    "Web Tech",
    "Intro to AI",
    "FDE",
    "Calculus",
    "Marketing",
    "International Trade",
    "Supply Chain",
    "Leadership",
    "Africanas",
    "Financial Accounting",
    "Microeconomics",
    "Data Analytics"
]


for course in course_columns:

    data[course] = data[course].astype(str).str.strip()

    
    data[course] = pd.to_numeric(
        data[course],
        errors="coerce"
    )


print("CLEANING COMPLETE")
print("-----------------")

print("\nNumber of students:", len(data))

print("\nCourse rating data types:")
print(data[course_columns].dtypes)

print("\nCourse rating summary:")
print(data[course_columns].describe())

print("\nUnrated responses per course:")
print(data[course_columns].isna().sum())

# Save the cleaned data
data.to_csv("data/cleaned_survey.csv", index=False)

print("\nCleaned data saved successfully!")
