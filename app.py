import streamlit as st
import random
from PyPDF2 import PdfReader

# =========================
# TITLE
# =========================

st.title("AI-Powered Interview Preparation Assistant")

# =========================
# ROLE INPUT
# =========================

role = st.text_input("Enter Job Role")

# =========================
# RESUME UPLOAD
# =========================

uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

# =========================
# QUESTION DATABASE
# =========================

questions = {

    "java developer": [
        "What is JVM?",
        "Explain OOPs concepts.",
        "Difference between ArrayList and LinkedList.",
        "What is multithreading?",
        "Explain exception handling in Java."
    ],

    "python developer": [
        "What are Python decorators?",
        "Explain list comprehension.",
        "Difference between tuple and list.",
        "What is pandas?",
        "Explain exception handling in Python."
    ],

    "data analyst": [
        "What is data cleaning?",
        "Explain SQL joins.",
        "What is pandas?",
        "Difference between supervised and unsupervised learning.",
        "What is data visualization?"
    ],

    "ai engineer": [
        "What is artificial intelligence?",
        "Difference between AI and ML.",
        "What is deep learning?",
        "Explain neural networks.",
        "What is NLP?"
    ],

    "network engineer": [
        "What is IP address?",
        "Difference between TCP and UDP.",
        "Explain OSI model.",
        "What is subnetting?",
        "What is DNS?"
    ],

    "ethical hacker": [
        "What is phishing?",
        "Explain firewall.",
        "What is SQL injection?",
        "What is malware?",
        "What is penetration testing?"
    ]
}

# =========================
# EXPECTED ANSWERS
# =========================

expected_answers = {

    "What is JVM?":
    ["java", "virtual machine", "bytecode"],

    "Explain OOPs concepts.":
    ["inheritance", "polymorphism", "encapsulation", "abstraction"],

    "What is multithreading?":
    ["multiple", "threads", "simultaneously"],

    "What are Python decorators?":
    ["function", "wrapper", "modify"],

    "What is artificial intelligence?":
    ["machine", "human intelligence", "smart"],

    "What is NLP?":
    ["natural language", "processing", "text"],

    "What is SQL injection?":
    ["database", "query", "attack"],

    "What is DNS?":
    ["domain", "ip", "server"]
}

# =========================
# SKILL DATABASE
# =========================

skills_db = {

    "Python": ["python", "flask", "django"],

    "Java": ["java", "spring", "jsp"],

    "SQL": ["sql", "mysql", "database"],

    "Machine Learning": [
        "machine learning",
        "tensorflow",
        "pytorch"
    ],

    "Networking": [
        "networking",
        "router",
        "switch"
    ],

    "Cyber Security": [
        "cyber security",
        "kali linux",
        "penetration testing"
    ]
}

# =========================
# SKILL TO ROLE MAPPING
# =========================

skill_questions = {

    "Python": "python developer",

    "Java": "java developer",

    "Machine Learning": "ai engineer",

    "Networking": "network engineer",

    "Cyber Security": "ethical hacker"
}

# =========================
# RESUME TEXT EXTRACTION
# =========================

resume_text = ""

if uploaded_file is not None:

    pdf_reader = PdfReader(uploaded_file)

    for page in pdf_reader.pages:
        text = page.extract_text()

        if text:
            resume_text += text

    st.subheader("Extracted Resume Text")

    st.write(resume_text[:1000])

    # =========================
    # SKILL DETECTION
    # =========================

    detected_skills = []

    resume_lower = resume_text.lower()

    for skill, keywords in skills_db.items():

        for keyword in keywords:

            if keyword in resume_lower:

                detected_skills.append(skill)

                break

    # Remove duplicates
    detected_skills = list(set(detected_skills))

    st.subheader("Detected Skills")

    for skill in detected_skills:
        st.success(skill)

    st.session_state.skills = detected_skills

# =========================
# AUTO QUESTION GENERATION
# =========================

if "skills" in st.session_state:

    st.subheader("AI Generated Questions From Resume")

    auto_questions = []

    for skill in st.session_state.skills:

        if skill in skill_questions:

            role_name = skill_questions[skill]

            if role_name in questions:

                auto_questions.extend(

                    random.sample(
                        questions[role_name],
                        min(2, len(questions[role_name]))
                    )
                )

    auto_questions = list(set(auto_questions))

    st.session_state.questions = auto_questions

    for i, q in enumerate(auto_questions, start=1):

        st.write(f"{i}. {q}")

# =========================
# MANUAL QUESTION GENERATION
# =========================

if st.button("Generate Questions"):

    role_lower = role.lower()

    if role_lower in questions:

        st.subheader("Interview Questions")

        selected_questions = random.sample(
            questions[role_lower],
            min(5, len(questions[role_lower]))
        )

        st.session_state.questions = selected_questions

        for i, q in enumerate(selected_questions, start=1):
            st.write(f"{i}. {q}")

    else:
        st.error("Role not found.")

# =========================
# ANSWER EVALUATION
# =========================

if "questions" in st.session_state:

    st.subheader("Answer Evaluation")

    selected_question = st.selectbox(
        "Select Question",
        st.session_state.questions
    )

    user_answer = st.text_area(
        "Enter Your Answer"
    )

    if st.button("Evaluate Answer"):

        answer = user_answer.lower()

        keywords = expected_answers.get(
            selected_question,
            []
        )

        matched = 0

        for word in keywords:

            if word in answer:
                matched += 1

        # Prevent division by zero
        if len(keywords) > 0:
            score = (matched / len(keywords)) * 10
        else:
            score = 0

        st.subheader("Evaluation Result")

        st.write(f"Score: {round(score, 1)}/10")

        if score >= 8:
            st.success("Excellent Answer")

        elif score >= 5:
            st.warning("Good Answer, can improve")

        else:
            st.error("Need Improvement")

        st.write("Expected Keywords:")
        st.write(keywords)