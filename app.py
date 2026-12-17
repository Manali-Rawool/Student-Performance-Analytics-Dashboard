
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page Configuration
st.set_page_config(

# Custom Dashboard Styling
st.markdown("""
<style>
    .main {
        background-color: #f8fafc;
    }

    h1 {
        color: #16325c;
        font-weight: 700;
    }

    h2, h3 {
        color: #23456b;
    }

    [data-testid="stMetric"] {
        background-color: white;
        border: 1px solid #e2e8f0;
        padding: 18px;
        border-radius: 12px;
        box-shadow: 0 2px 6px rgba(0,0,0,0.05);
    }

    [data-testid="stSidebar"] {
        background-color: #eef4fb;
    }

    div[data-testid="stDownloadButton"] button {
        background-color: #16325c;
        color: white;
        border-radius: 8px;
    }
</style>
""", unsafe_allow_html=True)

    page_title="Student Performance Analytics",
    page_icon="🎓",
    layout="wide"
)

# Load Dataset
@st.cache_data
def load_data():
    df = pd.read_csv("data/student_performance_analyzed.csv")
    return df

df = load_data()

# Dashboard Title
st.title("🎓 Student Performance Analytics Dashboard")
st.markdown(
    "An interactive dashboard to analyze student academic performance, "
    "attendance and study patterns."
)

st.divider()

# Sidebar Filters
st.sidebar.header("Dashboard Filters")

gender_options = ["All"] + sorted(df["Gender"].unique().tolist())
selected_gender = st.sidebar.selectbox("Select Gender", gender_options)

search_name = st.sidebar.text_input("Search Student Name")

result_options = ["All", "Pass", "Fail"]
selected_result = st.sidebar.selectbox("Select Result", result_options)

filtered_df = df.copy()

if selected_gender != "All":
    filtered_df = filtered_df[
        filtered_df["Gender"] == selected_gender
    ]

if selected_result != "All":
    filtered_df = filtered_df[
        filtered_df["Result"] == selected_result
    ]

if search_name:
    filtered_df = filtered_df[
        filtered_df["Student_Name"].str.contains(
            search_name, case=False, na=False
        )
    ]

# KPI Metrics
st.subheader("📊 Key Performance Indicators")

total_students = len(filtered_df)
average_marks = filtered_df["Average_Marks"].mean()
average_attendance = filtered_df["Attendance"].mean()

if total_students > 0:
    pass_percentage = (
        (filtered_df["Result"] == "Pass").sum()
        / total_students
    ) * 100
else:
    pass_percentage = 0
    average_marks = 0
    average_attendance = 0

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Students", total_students)
col2.metric("Average Marks", f"{average_marks:.2f}%")
col3.metric("Average Attendance", f"{average_attendance:.2f}%")
col4.metric("Pass Percentage", f"{pass_percentage:.2f}%")

st.divider()

if filtered_df.empty:
    st.warning("No students found. Please change the filters.")
else:
    # Subject-wise Performance
    st.subheader("📚 Subject-wise Performance")

    subject_average = filtered_df[
        ["Math_Marks", "Science_Marks", "English_Marks"]
    ].mean()

    fig1, ax1 = plt.subplots(figsize=(8, 4))
    ax1.bar(
        ["Mathematics", "Science", "English"],
        subject_average.values
    )
    ax1.set_ylabel("Average Marks")
    ax1.set_ylim(0, 100)
    ax1.set_title("Average Marks by Subject")
    ax1.grid(axis="y", alpha=0.3)

    st.pyplot(fig1)
    plt.close(fig1)

    # Pass Fail Distribution
    st.subheader("📈 Pass / Fail Distribution")

    result_counts = filtered_df["Result"].value_counts()

    fig2, ax2 = plt.subplots(figsize=(6, 4))
    ax2.pie(
        result_counts.values,
        labels=result_counts.index,
        autopct="%1.1f%%",
        startangle=90
    )
    ax2.set_title("Student Result Distribution")

    st.pyplot(fig2)
    plt.close(fig2)

    # Attendance vs Marks
    st.subheader("📊 Attendance vs Academic Performance")

    fig3, ax3 = plt.subplots(figsize=(8, 4))
    ax3.scatter(
        filtered_df["Attendance"],
        filtered_df["Average_Marks"],
        alpha=0.6
    )
    ax3.set_xlabel("Attendance (%)")
    ax3.set_ylabel("Average Marks")
    ax3.set_title("Attendance vs Average Marks")
    ax3.grid(alpha=0.3)

    st.pyplot(fig3)
    plt.close(fig3)

    # Study Hours vs Marks
    st.subheader("⏱️ Study Hours vs Performance")

    study_analysis = filtered_df.groupby(
        "Study_Hours"
    )["Average_Marks"].mean()

    fig4, ax4 = plt.subplots(figsize=(8, 4))
    ax4.plot(
        study_analysis.index,
        study_analysis.values,
        marker="o"
    )
    ax4.set_xlabel("Daily Study Hours")
    ax4.set_ylabel("Average Marks")
    ax4.set_title("Study Hours vs Average Marks")
    ax4.grid(alpha=0.3)

    st.pyplot(fig4)
    plt.close(fig4)

    # Student Records
    st.subheader("👨‍🎓 Student Performance Records")

    st.dataframe(
        filtered_df[
            [
                "Student_ID",
                "Student_Name",
                "Gender",
                "Attendance",
                "Study_Hours",
                "Average_Marks",
                "Result"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

    # Download Filtered Data
    csv_data = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download Student Data",
        data=csv_data,
        file_name="student_performance_report.csv",
        mime="text/csv"
    )

st.divider()

st.caption(
    "Student Performance Analytics Dashboard | "
    "Built using Python, Pandas, Matplotlib and Streamlit"
)
