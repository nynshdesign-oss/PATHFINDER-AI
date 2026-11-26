PATHFINDER AI - Class 11 AI Capstone

WHAT IT DOES
PATHFINDER AI is a simple academic guidance prototype. It collects a student's
Class 10 marks, interests, skills, preferred activities and future interests.
It compares the answers with three broad streams: Science, Commerce and Humanities.
It displays profile-alignment scores, explanations and information about subjects
and possible future pathways.

IMPORTANT
This is an exploratory school project, not a validated psychometric test or an
official eligibility checker. Marks do not determine a student's worth or
automatically decide which stream they can choose. Subject availability and
eligibility rules vary by school, board and institution.

HOW TO RUN

1. Install Python.
2. Open a terminal inside the PATHFINDER_AI folder.
3. Install the required packages:

   pip install -r requirements.txt

4. Run the application:

   streamlit run app.py

5. Streamlit will open the application in your browser.

PROJECT FILES
app.py              Main Streamlit interface
recommendation.py   Weighted scoring and guidance logic
subjects.py         Stream and career information
requirements.txt   Required Python libraries

SCORING
Interests: 30%
Academic performance: 25%
Skills: 20%
Preferred activities: 15%
Career interests: 10%

Scores show overlap with the answers supplied. They are not predictions of
future success and should not be used as the only basis for choosing subjects.
