# ElectiveMatch

## 1. Project Overview

ElectiveMatch is an AI-powered elective course recommendation system designed to help Ashesi University students identify elective courses that align with their academic interests, career aspirations and preferences.

The system uses student survey responses and Ashesi's academic course catalogue to generate personalised course recommendations.

## 2. Problem Statement

Students may find it difficult to identify elective courses that match their interests, career goals and academic eligibility.

ElectiveMatch addresses this problem by using recommendation techniques to help students discover relevant courses and make more informed elective choices.

## 3. Project Objectives

- Recommend elective courses based on students' interests and career directions.
- Use student ratings and preferences to generate personalised recommendations.
- Filter courses according to students' academic majors and recorded eligibility.
- Combine different recommendation techniques to provide useful suggestions.

## 4. Data Sources

The project uses two main datasets:

**Student survey dataset**
- Contains 90 student responses.
- Includes academic majors, year groups, areas of interest, career directions and course ratings.
- Used to understand student preferences and support collaborative filtering.

**Ashesi Academic Catalogue 2026–2027**
- Used to construct a dataset of 57 courses.
- Contains course codes, names, departments, eligibility information, prerequisites and descriptions.

## 5. Recommendation Techniques

### Content-Based Filtering

This approach compares students' interests and career directions with course names and descriptions using TF-IDF vectorisation and cosine similarity.

Keyword expansion is also used to include related terms and improve matching.

### Collaborative Filtering

This approach uses patterns in student course ratings to predict how a student may rate courses they have not yet rated.

The implementation uses Singular Value Decomposition (SVD).

### Hybrid Recommendation

The hybrid recommender combines content-based similarity scores and collaborative filtering predictions.

The two sources are combined using weighted scores, with available scores used when one recommendation component does not have a matching course.

## 6. Course Eligibility

The system filters courses according to the student's selected major and the eligibility information recorded in the course dataset.

Prerequisite information is included in the course data but is not fully enforced as an automated prerequisite-checking mechanism.

## 7. Evaluation

The collaborative filtering model was evaluated using a holdout approach. Some observed student ratings were hidden, and the model predicted those ratings using the remaining information.

A rating of 4 or 5 was treated as a positive preference for the precision and recall calculations.

### Collaborative Filtering Results

- RMSE: 1.2170
- Precision@5: 0.4341
- Recall@5: 0.9009

### Popularity Baseline Results

- RMSE: 1.1743
- Precision@5: 0.4500
- Recall@5: 0.9340

The popularity baseline performed slightly better than collaborative filtering on this evaluation dataset.

The precision and recall figures measure ranking among held-out rated survey categories, not recommendations across the entire academic catalogue.

### Catalogue Coverage

- Courses eligible for at least one major: 42
- Unique courses recommended: 22
- Catalogue coverage: 52.38%

This indicates that the content-based recommendation system recommended 22 distinct courses out of the 42 courses eligible for at least one major across the evaluated student profiles.

## 8. Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- PyMuPDF

## 9. Project Structure

```text
ElectiveMatch/
│
├── app.py
├── analyse_data.py
├── clean_data.py
├── check_data.py
├── explore_preferences.py
├── build_courses.py
├── extract_catalogue.py
├── extract_descriptions.py
├── evaluate_collaborative.py
├── evaluate_coverage.py
│
├── data/
│   ├── survey_responses.csv
│   ├── cleaned_survey.csv
│   ├── courses.csv
│   └── Ashesi-Academic-Catalog-2026-2027.pdf
│
├── models/
│   ├── content_based.py
│   ├── collaborative_filtering.py
│   ├── hybrid_recommender.py
│   └── content_based_backup.py
│
├── utils/
│   └── eligibility.py
│
├── assets/
├── pages/
└── requirements.txt
```

## 10. Installation and Execution

### Requirements

- Python 3.10 or later
- pip

### Setup

Clone or download the project and navigate into its directory.

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal to access ElectiveMatch.

## 11. Limitations

- The survey contains only 90 student responses, which may not represent the preferences of the entire student population.
- Some courses in the catalogue have missing descriptions.
- Some eligibility classifications rely on assumptions based on the available catalogue information.
- Prerequisites are displayed but are not comprehensively checked by the system.
- Collaborative filtering is limited to the 13 course categories represented in the survey.
- Some survey categories do not map directly to individual courses in the catalogue.
- The popularity baseline performed slightly better than collaborative filtering in the current evaluation.
- Recommendation similarity scores are not probabilities or guarantees that a student will enjoy a course.

## 12. Future Improvements

- Collect more student responses to improve recommendation quality.
- Improve course eligibility and prerequisite verification.
- Expand the mapping between survey categories and catalogue courses.
- Explore more advanced recommendation algorithms.
- Improve the recommendation evaluation using a larger and more comprehensive test dataset.

## 13. Conclusion

ElectiveMatch demonstrates how artificial intelligence and recommendation techniques can support elective course selection.

By combining student preferences, course information and academic eligibility, the system provides students with personalised suggestions to help guide their elective choices.
