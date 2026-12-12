
import streamlit as st
import html

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="The Enchanted Academy",
    page_icon="✦",
    layout="wide"
)

SUBJECTS = [
    "Mathematics",
    "Science",
    "English",
    "Computer Science",
    "Social Studies"
]

HOUSES = {
    "Gryffindor": {
        "color": "#a94b4b",
        "motto": "Where dwell the brave at heart",
        "icon": "♜",
        "logic": "Students with strong performance in Mathematics and Science.",
        "criteria": "Mathematics + Science"
    },

    "Slytherin": {
        "color": "#4b9878",
        "motto": "Those cunning folk use any means",
        "icon": "♜",
        "logic": "Students with strong performance in Mathematics and Computer Science.",
        "criteria": "Mathematics + Computer Science"
    },

    "Ravenclaw": {
        "color": "#668fc1",
        "motto": "Where wit and learning prevail",
        "icon": "✧",
        "logic": "Students with strong performance in English and Computer Science.",
        "criteria": "English + Computer Science"
    },

    "Hufflepuff": {
        "color": "#c49a48",
        "motto": "Where they are just and loyal",
        "icon": "✦",
        "logic": "Students with consistent performance across all five subjects.",
        "criteria": "Average of all five subjects"
    }
}

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "students" not in st.session_state:
    st.session_state.students = []

if "next_house" not in st.session_state:
    st.session_state.next_house = 0


# --------------------------------------------------
# GRADE CALCULATION
# --------------------------------------------------

def calculate_grade(percentage):
    if percentage >= 90:
        return "O"
    elif percentage >= 80:
        return "A+"
    elif percentage >= 70:
        return "A"
    elif percentage >= 60:
        return "B"
    else:
        return "C"


def calculate_student(marks):
    total = sum(marks.values())
    percentage = total / 5
    grade = calculate_grade(percentage)

    status = "PASS" if all(mark >= 40 for mark in marks.values()) else "FAIL"

    return total, percentage, grade, status


def assign_house(marks):

    house_scores = {
        "Gryffindor": (marks["Mathematics"] + marks["Science"]) / 2,

        "Slytherin": (marks["Mathematics"] + marks["Computer Science"]) / 2,

        "Ravenclaw": (marks["English"] + marks["Computer Science"]) / 2,

        "Hufflepuff": sum(marks.values()) / 5
    }

    assigned_house = max(house_scores, key=house_scores.get)

    return assigned_house


def average(values):
    return sum(values) / len(values) if values else None


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;500;600;700&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500&display=swap');

:root {
    --gold: #e5c158;
    --gold-dark: #b88c36;
    --cream: #d1cfc9;
    --muted: #85847f;
    --background: #0b0c0e;
    --panel: #111215;
    --border: rgba(255,255,255,0.12);
}

.stApp {
    background:
        radial-gradient(ellipse at 85% 10%,
            rgba(116, 81, 35, 0.13), transparent 35%),
        radial-gradient(ellipse at 10% 60%,
            rgba(56, 49, 75, 0.12), transparent 40%),
        linear-gradient(135deg, #0b0c0e, #121316);
    color: var(--cream);
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 4rem;
    max-width: 1450px;
}

h1, h2, h3 {
    font-family: 'Cinzel', serif !important;
    color: var(--gold) !important;
    letter-spacing: 1px;
}

p, label, input, button, div {
    font-family: 'Cormorant Garamond', serif;
}

p, label {
    color: var(--cream);
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: #101114;
}

/* NAVIGATION */

.navbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid var(--border);
    padding: 12px 0 20px 0;
    margin-bottom: 38px;
}

.nav-links {
    display: flex;
    gap: 30px;
    flex-wrap: wrap;
}

.nav-links a {
    color: #c9c5b9;
    text-decoration: none;
    font-family: 'Cinzel', serif;
    font-size: 11px;
    letter-spacing: 1.5px;
    transition: 0.3s;
}

.nav-links a:hover {
    color: var(--gold);
    text-shadow: 0 0 10px #e5a93c;
}

.academy-tag {
    color: var(--gold);
    font-family: 'Cinzel', serif;
    font-size: 10px;
    letter-spacing: 2px;
}

/* HERO */

.hero {
    display: grid;
    grid-template-columns: 1.3fr 0.7fr;
    gap: 25px;
    align-items: center;
    margin-bottom: 45px;
}

.hero-eyebrow {
    color: #bba66f;
    font-family: 'Cinzel', serif;
    font-size: 12px;
    letter-spacing: 3px;
    margin-bottom: 18px;
}

.hero-title {
    color: #e5c158;
    font-family: 'Cinzel', serif;
    font-size: clamp(32px, 4.2vw, 58px);
    line-height: 1.25;
    text-shadow: 0 0 22px rgba(229,193,88,0.15);
}

.hero-subtitle {
    color: #aaa79e;
    font-size: 21px;
    margin-top: 15px;
    margin-bottom: 24px;
}

.hero-art {
    min-height: 310px;
    border: 1px solid rgba(229,193,88,0.2);
    border-radius: 18px;
    background:
        radial-gradient(circle at 50% 35%,
            rgba(229,193,88,0.23), transparent 22%),
        radial-gradient(ellipse at 50% 90%,
            rgba(101,77,46,0.45), transparent 55%),
        linear-gradient(145deg, #19191d, #0e1014);
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    position: relative;
    overflow: hidden;
    box-shadow: inset 0 0 55px rgba(0,0,0,0.7);
}

.moon {
    width: 105px;
    height: 105px;
    border-radius: 50%;
    background: radial-gradient(circle at 35% 35%,
        #fff0bd, #c49b4e 70%, #72542b);
    box-shadow: 0 0 55px rgba(229,193,88,0.28);
    margin-bottom: 20px;
}

.castle {
    font-size: 78px;
    color: #b99a58;
    text-shadow: 0 0 20px rgba(229,193,88,0.3);
}

.art-caption {
    font-family: 'Cinzel', serif;
    font-size: 11px;
    letter-spacing: 3px;
    color: #bba66f;
    margin-top: 8px;
}

/* SECTION HEADINGS */

.section-heading {
    font-family: 'Cinzel', serif;
    font-size: 25px;
    color: var(--gold);
    margin-top: 40px;
    margin-bottom: 5px;
}

.section-subtitle {
    color: #85847f;
    font-size: 17px;
    margin-bottom: 20px;
}

/* KPI CARDS */

.kpi-card {
    background: linear-gradient(145deg, #17181b, #101114);
    border: 1px solid var(--border);
    border-radius: 13px;
    padding: 20px;
    min-height: 115px;
}

.kpi-number {
    font-family: 'Cinzel', serif;
    font-size: 34px;
    color: var(--gold);
}

.kpi-label {
    font-size: 15px;
    color: #aaa79e;
    letter-spacing: 1px;
}

/* STUDENT CARDS */

.student-card {
    background: #111215;
    border: 1px solid rgba(255,255,255,0.13);
    border-radius: 13px;
    padding: 19px 15px;
    min-height: 140px;
    transition: 0.3s;
    margin-bottom: 10px;
}

.student-card:hover {
    border-color: rgba(229,193,88,0.65);
    box-shadow: 0 0 20px rgba(229,169,60,0.09);
    transform: translateY(-3px);
}

.student-name {
    font-family: 'Cormorant Garamond', serif;
    font-style: italic;
    font-size: 23px;
    color: var(--gold);
}

.student-info {
    font-size: 15px;
    color: #aaa79e;
    margin-top: 8px;
}

/* SUBJECT CARDS */

.subject-card {
    background: linear-gradient(160deg, #191a1e, #101114);
    border: 1px solid var(--border);
    border-radius: 13px;
    padding: 18px 10px;
    min-height: 170px;
    text-align: center;
    transition: 0.3s;
}

.subject-card:hover {
    border-color: var(--gold-dark);
    box-shadow: 0 0 15px rgba(229,193,88,0.1);
}

.subject-name {
    color: #d1cfc9;
    font-family: 'Cinzel', serif;
    font-size: 13px;
    min-height: 40px;
}

.subject-icon {
    font-size: 35px;
    color: var(--gold);
    margin: 15px 0;
    text-shadow: 0 0 14px rgba(229,193,88,0.45);
}

.subject-average {
    color: var(--gold);
    font-size: 19px;
}

/* HOUSE CARDS */

.house-card {
    border: 1px solid var(--house-color);
    background: linear-gradient(145deg,
        var(--house-tint), #111215);
    border-radius: 13px;
    padding: 20px 14px;
    min-height: 175px;
}

.house-name {
    font-family: 'Cinzel', serif;
    color: var(--house-color);
    font-size: 18px;
}

.house-motto {
    font-style: italic;
    font-size: 15px;
    color: #b7b3aa;
    margin: 12px 0;
}

.house-score {
    font-size: 21px;
    color: var(--house-color);
}

/* BUTTONS */

.stButton button,
.stFormSubmitButton button {
    background: linear-gradient(135deg, #c49b4e, #98702d) !important;
    color: #17130c !important;
    border: 1px solid #e5c158 !important;
    border-radius: 7px !important;
    font-family: 'Cinzel', serif !important;
    font-size: 12px !important;
    letter-spacing: 1px !important;
    transition: 0.3s !important;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background: #e5c158 !important;
    box-shadow: 0 0 18px rgba(229,193,88,0.35);
    transform: translateY(-2px);
}

.stFormSubmitButton button {
    width: 100%;
}

/* INPUTS */

[data-testid="stTextInput"] input,
[data-testid="stNumberInput"] input {
    background: #191a1e !important;
    color: #eee4ca !important;
    border: 1px solid rgba(255,255,255,0.18) !important;
    border-radius: 7px !important;
}

[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background: #191a1e;
    border-color: rgba(255,255,255,0.15);
    color: #eee4ca;
}

div[data-testid="stForm"] {
    background: #111215;
    border: 1px solid rgba(229,193,88,0.25);
    border-radius: 14px;
    padding: 25px;
}

hr {
    border-color: rgba(255,255,255,0.12);
}

[data-testid="stExpander"] {
    background: #111215;
    border: 1px solid var(--border);
    border-radius: 10px;
}
[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p,
[data-testid="stExpander"] summary span {
    color: #e5c158 !important;
}

@media(max-width: 750px) {
    .hero {
        grid-template-columns: 1fr;
    }
    .hero-art {
        min-height: 220px;
    }
    .nav-links {
        gap: 12px;
    }
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# NAVIGATION BAR
# --------------------------------------------------

st.markdown("""
<div class="navbar">
    <div class="nav-links">
        <a href="#home">HOME</a>
        <a href="#enrolment">ENROLMENT</a>
        <a href="#students">STUDENTS</a>
        <a href="#subjects">SUBJECTS</a>
        <a href="#houses">HOUSES</a>
    </div>
    <div class="academy-tag">✦ THE ACADEMY ✦</div>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------

st.markdown('<div id="home"></div>', unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <div>
        <div class="hero-eyebrow">✦ THE SCHOOL OF EXCELLENCE ✦</div>
        <div class="hero-title">
            Welcome to<br>
            The Enchanted Academy
        </div>
        <div class="hero-subtitle">
            Where every mind holds magic and every mark tells a story.
        </div>
    </div>
    <div class="hero-art">
        <div class="moon"></div>
        <div class="castle">♜</div>
        <div class="art-caption">KNOWLEDGE • WISDOM • EXCELLENCE</div>
    </div>
</div>
""", unsafe_allow_html=True)

# HERO ACTIONS

action1, action2, empty = st.columns([1, 1, 3])

with action1:
    st.button("✦ Enrol Student", use_container_width=True,
              on_click=lambda: st.session_state.update(
                  {"show_enrolment": True}
              ))

with action2:
    st.markdown(
        '<a href="#subjects" style="display:block;text-align:center;'
        'padding:9px;border:1px solid #b88c36;border-radius:7px;'
        'color:#e5c158;text-decoration:none;font-family:Cinzel;'
        'font-size:12px;">VIEW ANALYTICS ↓</a>',
        unsafe_allow_html=True
    )

# --------------------------------------------------
# KPI STATISTICS
# --------------------------------------------------

students = st.session_state.students

k1, k2, k3 = st.columns(3)

with k1:
    st.markdown("""
    <div class="kpi-card">
        <div class="kpi-number">04</div>
        <div class="kpi-label">ACADEMY HOUSES</div>
    </div>
    """, unsafe_allow_html=True)

with k2:
    st.markdown("""
    <div class="kpi-card">
        <div class="kpi-number">05</div>
        <div class="kpi-label">CORE SUBJECTS</div>
    </div>
    """, unsafe_allow_html=True)

with k3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-number">{len(students):02d}</div>
        <div class="kpi-label">ENROLLED STUDENTS</div>
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# ENROLMENT SECTION
# --------------------------------------------------

st.markdown('<div id="enrolment"></div>', unsafe_allow_html=True)

if "show_enrolment" not in st.session_state:
    st.session_state.show_enrolment = True

st.markdown('<div class="section-heading">Student Enrolment</div>',
            unsafe_allow_html=True)

st.markdown(
    '<div class="section-subtitle">Enter the details of a new academy student.</div>',
    unsafe_allow_html=True
)

with st.expander("✦ Open the Enrolment Form",
                 expanded=st.session_state.show_enrolment):

    with st.form("student_enrolment", clear_on_submit=True):

        name = st.text_input("Student Name")
        roll = st.text_input("Roll Number")

        st.markdown("### ✦ Academic Marks ✦")

        c1, c2, c3 = st.columns(3)

        with c1:
            math = st.number_input("Mathematics", 0, 100, 0)
            science = st.number_input("Science", 0, 100, 0)

        with c2:
            english = st.number_input("English", 0, 100, 0)
            computer = st.number_input("Computer Science", 0, 100, 0)

        with c3:
            social = st.number_input("Social Studies", 0, 100, 0)

        submitted = st.form_submit_button("✦ ENROL STUDENT ✦")

        if submitted:
            if not name.strip() or not roll.strip():
                st.error("Please enter both student name and roll number.")

            elif any(s["roll"].lower() == roll.strip().lower()
                     for s in students):
                st.error("This roll number is already enrolled.")

            else:
                marks = {
                    "Mathematics": math,
                    "Science": science,
                    "English": english,
                    "Computer Science": computer,
                    "Social Studies": social
                }

                total, percentage, grade, status = calculate_student(marks)

                student = {
                    "name": name.strip(),
                    "roll": roll.strip(),
                    "marks": marks,
                    "total": total,
                    "percentage": percentage,
                    "grade": grade,
                    "status": status,
                    "house": assign_house(marks)
                }

                st.session_state.students.append(student)
                st.session_state.show_enrolment = False

                st.success(
                    f"Welcome to the Academy, {name.strip()}!"
                )
                st.rerun()


# --------------------------------------------------
# STUDENT HIGHLIGHT
# --------------------------------------------------

st.markdown('<div id="students"></div>', unsafe_allow_html=True)

st.markdown('<div class="section-heading">Student Highlight</div>',
            unsafe_allow_html=True)

st.markdown(
    '<div class="section-subtitle">Discover the scholars of our academy.</div>',
    unsafe_allow_html=True
)

sort_option = st.selectbox(
    "Sort by",
    ["Recently Enrolled", "Name", "Highest Percentage",
     "Lowest Percentage"],
    key="student_sort"
)

sorted_students = students.copy()

if sort_option == "Name":
    sorted_students.sort(key=lambda x: x["name"].lower())
elif sort_option == "Highest Percentage":
    sorted_students.sort(key=lambda x: x["percentage"], reverse=True)
elif sort_option == "Lowest Percentage":
    sorted_students.sort(key=lambda x: x["percentage"])
else:
    sorted_students.reverse()

if not sorted_students:
    st.markdown("""
    <div style="
        background: #17181b;
        border: 1px solid rgba(229,193,88,0.3);
        border-radius: 12px;
        padding: 22px;
        color: #d1cfc9;
        font-size: 18px;
        text-align: center;
    ">
        ✦ No students enrolled yet. Begin by enrolling your first scholar. ✦
    </div>
    """, unsafe_allow_html=True)

for start in range(0, len(sorted_students), 4):
    student_row = sorted_students[start:start + 4]
    cols = st.columns(4)

    for col, student in zip(cols, student_row):
        with col:
            safe_name = html.escape(student["name"])
            safe_roll = html.escape(student["roll"])
            house = student["house"]

            st.markdown(f"""
            <div class="student-card">
                <div class="student-name">{safe_name}</div>
                <div class="student-info">
                    Roll No: {safe_roll}<br>
                    House: {house}<br>
                    Grade: {student['grade']}<br>
                    Status: {student['status']}
                </div>
            </div>
            """, unsafe_allow_html=True)

            with st.expander("View Report Card"):
                st.markdown(f"**{safe_name}**")
                st.write(f"House: {house}")
                st.write(f"Total: {student['total']} / 500")
                st.write(f"Percentage: {student['percentage']:.2f}%")
                st.write(f"Grade: {student['grade']}")
                st.write(f"Result: {student['status']}")

                st.markdown("**Subject Breakdown**")
                for subject, mark in student["marks"].items():
                    st.write(f"{subject}: {mark}/100")


# --------------------------------------------------
# SUBJECT ANALYTICS
# --------------------------------------------------

st.markdown('<div id="subjects"></div>', unsafe_allow_html=True)

st.markdown('<div class="section-heading">Master the Subjects</div>',
            unsafe_allow_html=True)

st.markdown(
    '<div class="section-subtitle">Knowledge is the greatest form of magic.</div>',
    unsafe_allow_html=True
)

subject_filter = st.selectbox(
    "Filter by",
    ["All Subjects"] + SUBJECTS,
    key="subject_filter"
)

subject_icons = {
    "Mathematics": "∑",
    "Science": "⚗",
    "English": "✒",
    "Computer Science": "⌘",
    "Social Studies": "⚖"
}

selected_subjects = (
    SUBJECTS if subject_filter == "All Subjects"
    else [subject_filter]
)

subject_cols = st.columns(len(selected_subjects))

for col, subject in zip(subject_cols, selected_subjects):
    with col:
        marks = [
            student["marks"][subject]
            for student in students
        ]

        avg = average(marks)
        avg_text = f"{avg:.1f}%" if avg is not None else "—"

        grade_label = (
            calculate_grade(avg) if avg is not None
            else "Awaiting Records"
        )

        st.markdown(f"""
        <div class="subject-card">
            <div class="subject-name">{subject}</div>
            <div class="subject-icon">{subject_icons[subject]}</div>
            <div class="subject-average">{avg_text}</div>
            <div style="color:#85847f;font-size:13px;">
                Class Average • {grade_label}
            </div>
        </div>
        """, unsafe_allow_html=True)


# --------------------------------------------------
# ACADEMY HOUSES
# --------------------------------------------------

st.markdown('<div id="houses"></div>', unsafe_allow_html=True)

st.markdown('<div class="section-heading">Academy Houses</div>',
            unsafe_allow_html=True)

st.markdown(
    '<div class="section-subtitle">Four houses. One academy. Endless possibilities.</div>',
    unsafe_allow_html=True
)

house_filter = st.selectbox(
    "House Category",
    ["All Houses"] + list(HOUSES.keys()),
    key="house_filter"
)

selected_houses = (
    list(HOUSES.keys()) if house_filter == "All Houses"
    else [house_filter]
)

house_cols = st.columns(len(selected_houses))

for col, house_name in zip(house_cols, selected_houses):
    with col:

        house = HOUSES[house_name]

        members = [
            s for s in students if s["house"] == house_name
        ]

        house_avg = average(
            [s["percentage"] for s in members]
        )

        score = f"{house_avg:.1f}%" if house_avg is not None else "—"

        tint = house["color"] + "20"

        st.markdown(f"""
<div class="house-card" style="--house-color:{house['color']}; --house-tint:{tint};">
<div class="house-name">{house['icon']} {house_name}</div>
<div class="house-motto">{house['motto']}</div>
<div style="color:#d1cfc9;font-size:14px;margin-top:15px;">
<strong>Sorting Logic</strong><br>
{house['logic']}
</div>
<div style="color:#bba66f;font-size:13px;margin-top:10px;">
Criteria: {house['criteria']}
</div>
<div class="house-score">{score}</div>
<div style="color:#aaa79e;font-size:14px;">
{len(members)} Scholars
</div>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.markdown("""
<div style="text-align:center;padding:20px;">
    <div style="font-family:Cinzel;color:#d4af37;
                letter-spacing:3px;font-size:13px;">
        ✦ THE ENCHANTED ACADEMY ✦
    </div>
    <div style="color:#777;font-size:14px;margin-top:8px;">
        Where every mark tells a story.
    </div>
</div>
""", unsafe_allow_html=True)
