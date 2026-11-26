import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from recommendation import calculate_recommendations, get_guidance
from subjects import STREAMS

st.set_page_config(
    page_title="PATHFINDER AI",
    page_icon="🧭",
    layout="wide"
)

st.title("🧭 PATHFINDER AI")
st.subheader("Find a direction. Understand your options.")
st.write(
    "An academic guidance tool that explores your interests, marks, skills "
    "and future preferences to help you compare streams after Class 10."
)

st.info(
    "This tool provides exploratory guidance, not a final decision. "
    "Discuss subject combinations, school availability and eligibility with "
    "your teachers, parents or a qualified counsellor."
)

with st.form("student_assessment"):
    st.header("1. Student profile")
    name = st.text_input("Your name (optional)")
    st.caption("Enter your latest marks out of 100. If a subject was not studied, leave it blank.")

    c1, c2 = st.columns(2)
    with c1:
        maths = st.number_input("Mathematics marks", min_value=0, max_value=100, value=60)
        science = st.number_input("Science marks", min_value=0, max_value=100, value=60)
    with c2:
        english = st.number_input("English marks", min_value=0, max_value=100, value=60)
        social_science = st.number_input("Social Science marks", min_value=0, max_value=100, value=60)

    st.header("2. What interests you?")
    interest_options = [
        "Business and entrepreneurship",
        "Technology and computers",
        "Experiments and discovering how things work",
        "Environment and nature",
        "Society, people and culture",
        "History, politics and current affairs",
        "Writing, languages and communication",
        "Art, design and creativity",
        "Numbers, data and problem-solving",
        "Not sure yet"
    ]
    interests = st.multiselect(
        "Choose up to 5 things you enjoy or would like to explore",
        interest_options,
        max_selections=5
    )

    st.header("3. What skills describe you?")
    skill_options = [
        "Logical thinking",
        "Creativity",
        "Communication",
        "Numerical ability",
        "Research and observation",
        "Organising and leadership",
        "Critical thinking",
        "Practical / hands-on learning",
        "Not sure yet"
    ]
    skills = st.multiselect(
        "Choose the skills you recognise in yourself",
        skill_options,
        max_selections=5
    )

    st.header("4. Which activities would you enjoy?")
    activity_options = [
        "Managing a business or project",
        "Solving mathematical problems",
        "Conducting experiments",
        "Building or understanding technology",
        "Debating social issues",
        "Reading, writing or storytelling",
        "Designing or making creative work",
        "Investigating people and the past",
        "Not sure yet"
    ]
    activities = st.multiselect(
        "Select activities that sound interesting",
        activity_options,
        max_selections=5
    )

    st.header("5. What future areas interest you?")
    career_options = [
        "Business, finance or management",
        "Engineering or technology",
        "Medicine or life sciences",
        "Research or scientific careers",
        "Law, public policy or civil services",
        "Media, communication or writing",
        "Design, arts or creative industries",
        "Psychology or social sciences",
        "Still exploring"
    ]
    career_interest = st.selectbox("Choose one (or select still exploring)", career_options)

    submitted = st.form_submit_button("Analyse my profile", type="primary", use_container_width=True)

if submitted:
    marks = {
        "Mathematics": maths,
        "Science": science,
        "English": english,
        "Social Science": social_science
    }

    profile = {
        "interests": interests,
        "skills": skills,
        "activities": activities,
        "career": career_interest,
        "marks": marks
    }

    results = calculate_recommendations(profile)
    guidance = get_guidance(profile, results)

    st.divider()
    st.header(f"Your guidance report{', ' + name.strip() if name.strip() else ''}")

    if guidance["exploration_mode"]:
        st.warning(
            "You are still discovering your interests and strengths. "
            "That's completely okay. Rather than forcing a ranking, start by "
            "exploring the three streams below."
        )
    else:
        st.success("Your profile has been analysed. Here are the streams that currently align with your responses.")

    if not guidance["exploration_mode"]:
        best = results[0]
        st.subheader(f"Top match to explore: {best['stream']}")
        st.write(best["summary"])
        st.markdown("**Why it appeared in your results:**")
        for reason in best["reasons"]:
            st.write(f"- {reason}")
        st.caption(
            "A higher score means more overlap with your answers. It does not "
            "mean this stream is objectively better or that other streams are unsuitable."
        )

        chart_data = pd.DataFrame({
            "Stream": [r["stream"] for r in results],
            "Compatibility score": [r["score"] for r in results]
        }).sort_values("Compatibility score", ascending=True)

        fig, ax = plt.subplots()
        ax.barh(chart_data["Stream"], chart_data["Compatibility score"])
        ax.set_xlim(0, 100)
        ax.set_xlabel("Profile alignment score (out of 100)")
        ax.set_title("How each stream aligns with your answers")
        st.pyplot(fig)
        plt.close(fig)

    st.subheader("Explore all three streams")
    cols = st.columns(3)
    for col, result in zip(cols, results):
        with col:
            st.markdown(f"### {result['stream']}")
            if not guidance["exploration_mode"]:
                st.metric("Alignment score", f"{result['score']}/100")
            st.write(result["summary"])
            st.markdown("**Subjects to explore**")
            for subject in result["subjects"]:
                st.write(f"- {subject}")
            st.markdown("**Possible pathways**")
            for career in result["careers"]:
                st.write(f"- {career}")

    st.subheader("Your next steps")
    for item in guidance["next_steps"]:
        st.write(f"- {item}")

    st.caption(
        "PATHFINDER AI is a school-level prototype. Stream availability, subject "
        "combinations, prerequisites and career routes vary by school, board, "
        "institution and country. Verify details before making decisions."
    )

st.divider()
st.header("Explore streams even if you are unsure")
st.write(
    "You do not need to know your strengths today. Browse what each stream "
    "contains and the kinds of learning and future pathways it can lead to."
)

tabs = st.tabs(list(STREAMS.keys()))
for tab, (stream_name, details) in zip(tabs, STREAMS.items()):
    with tab:
        st.subheader(stream_name)
        st.write(details["description"])
        st.markdown("**Example subjects**")
        st.write(", ".join(details["subjects"]))
        st.markdown("**Possible future pathways**")
        st.write(", ".join(details["careers"]))
        st.markdown("**You may enjoy exploring this if you are curious about:**")
        st.write(", ".join(details["good_for"]))

st.caption("PATHFINDER AI | Class 11 Artificial Intelligence Capstone Project")
