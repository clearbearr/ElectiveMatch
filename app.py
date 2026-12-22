import streamlit as st
import pandas as pd

from models.content_based import recommend_courses
from models.collaborative_filtering import recommend_collaborative
from models.hybrid_recommender import recommend_hybrid


st.set_page_config(
    page_title="ElectiveMatch",
    page_icon="🎓",
    layout="wide"
)


@st.cache_data
def load_data():
    courses = pd.read_csv("data/courses.csv").fillna("")
    survey_data = pd.read_csv("data/cleaned_survey.csv")
    return courses, survey_data


try:
    courses, survey_data = load_data()
except Exception as error:
    st.error(f"Could not load the project datasets: {error}")
    st.stop()


st.title("🎓 ElectiveMatch")

st.subheader(
    "Find electives that match your interests "
    "and career aspirations."
)

st.write(
    "ElectiveMatch helps Ashesi students make "
    "more informed academic and career decisions "
    "through personalized recommendations."
)


st.header("Tell us about yourself")

student_major = st.selectbox(
    "What is your major?",
    [
        "Business Administration",
        "Management Information System",
        "Computer Science",
        "Engineering",
        "Law"
    ]
)

interests = st.multiselect(
    "What are your interests?",
    [
        "Technology",
        "Business",
        "Data Analysis",
        "Finance",
        "Entrepreneurship",
        "Artificial Intelligence",
        "Marketing",
        "Software Development",
        "Machine Learning",
        "Cybersecurity",
        "Leadership",
        "Research"
    ]
)

career_goal = st.selectbox(
    "What career interests you?",
    [
        "Software Developer",
        "Data Analyst",
        "Business Analyst",
        "Entrepreneur",
        "Financial Analyst",
        "Web Developer",
        "Machine Learning Engineer",
        "Business Intelligence Analyst",
        "Not sure yet"
    ]
)


st.header("Your course preferences")

st.write(
    "If you have taken or can rate any of these subjects, "
    "provide a rating from 1 to 5. "
    "You can leave subjects you have not rated untouched."
)

rating_columns = [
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

rating_inputs = {}

rating_col1, rating_col2 = st.columns(2)

for index, course in enumerate(rating_columns):
    column = rating_col1 if index % 2 == 0 else rating_col2

    with column:
        rating_inputs[course] = st.selectbox(
            course,
            ["Not rated", 1, 2, 3, 4, 5],
            key=f"rating_{course}"
        )


if st.button("Get My Recommendations", type="primary"):

    if not interests and career_goal == "Not sure yet":
        st.warning(
            "Please select at least one interest "
            "or choose a career goal."
        )

    else:
        student_interests = interests.copy()

        if career_goal != "Not sure yet":
            student_interests.append(career_goal)

        student_ratings = {
            course: rating
            for course, rating in rating_inputs.items()
            if rating != "Not rated"
        }

        st.header("Your Recommendations")

        try:
            content_results = recommend_courses(
                student_major,
                student_interests,
                courses,
                top_n=5
            )

            st.subheader("1. Content-Based Recommendations")

            st.caption(
                "These courses are selected by comparing "
                "your interests and career goals with "
                "course descriptions."
            )

            if content_results.empty:
                st.info(
                    "No matching courses were found. "
                    "Try selecting different interests."
                )
            else:
                st.dataframe(
                    content_results[
                        [
                            "course_code",
                            "course_name",
                            "similarity_score"
                        ]
                    ],
                    use_container_width=True,
                    hide_index=True
                )

            if len(student_ratings) >= 2:

                collaborative_results = recommend_collaborative(
                    student_ratings,
                    survey_data,
                    top_n=13
                )

                st.subheader("2. Collaborative Filtering Predictions")

                st.caption(
                    "These are predicted preferences for survey "
                    "subject categories, based on patterns in "
                    "the student survey."
                )

                st.dataframe(
                    collaborative_results,
                    use_container_width=True,
                    hide_index=True
                )

                hybrid_results = recommend_hybrid(
                    student_major,
                    student_interests,
                    student_ratings,
                    courses,
                    survey_data,
                    top_n=5
                )

                st.subheader("3. Hybrid Recommendations")

                st.caption(
                    "These combine content-based and collaborative "
                    "scores wherever reliable matching data is available."
                )

                if hybrid_results.empty:
                    st.info(
                        "No hybrid recommendations were found. "
                        "Try changing your interests or ratings."
                    )
                else:
                    st.dataframe(
                        hybrid_results[
                            [
                                "course_code",
                                "course_name",
                                "content_score",
                                "collaborative_score",
                                "hybrid_score"
                            ]
                        ],
                        use_container_width=True,
                        hide_index=True
                    )

            else:
                st.info(
                    "Rate at least two subjects to enable "
                    "collaborative filtering and hybrid recommendations. "
                    "Your content-based recommendations are available above."
                )

        except Exception as error:
            st.error(
                f"Something went wrong while generating "
                f"recommendations: {error}"
            )