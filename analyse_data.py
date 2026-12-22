
import pandas as pd


data = pd.read_csv("data/cleaned_survey.csv")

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


results = pd.DataFrame({
    "Course": course_columns,
    "Average Rating": [
        data[course].mean() for course in course_columns
    ],
    "Number of Ratings": [
        data[course].count() for course in course_columns
    ]
})


results = results.sort_values(
    by="Average Rating",
    ascending=False
)

print("\nELECTIVEMATCH: COURSE PREFERENCES")
print("---------------------------------")

print(results.round(2).to_string(index=False))


results.to_csv("data/course_analysis.csv", index=False)

print("\nAnalysis saved to data/course_analysis.csv")
