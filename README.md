
# Student Performance Analytics Dashboard

An interactive data analytics dashboard built using Python, Pandas, NumPy, Matplotlib, and Streamlit to analyze student academic performance, attendance, and study patterns.

## Project Overview

The Student Performance Analytics Dashboard provides insights into student academic performance through interactive visualizations and data analysis.

It helps analyze subject-wise marks, attendance, daily study hours, and overall student results.

## Features

- Analysis of 500 student records
- Key Performance Indicators (KPIs)
- Average marks and attendance analysis
- Subject-wise performance visualization
- Pass and Fail distribution
- Attendance vs Academic Performance
- Study Hours vs Performance
- Gender-based filtering
- Student name search
- Pass/Fail filtering
- Download filtered student data as CSV

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Streamlit
- CSV

## Project Structure

Student-Performance-Analytics-Dashboard/

├── data/

│   ├── student_performance.csv

│   └── student_performance_analyzed.csv

├── charts/

├── generate_dataset.py

├── analysis.py

├── app.py

├── requirements.txt

├── .gitignore

└── README.md

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to Project Folder

```bash
cd Student-Performance-Analytics-Dashboard
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Generate Dataset

```bash
python generate_dataset.py
```

### 5. Run Data Analysis

```bash
python analysis.py
```

### 6. Launch Dashboard

```bash
python -m streamlit run app.py
```

## Sample Dataset

This project uses 500 programmatically generated synthetic student records for demonstration and educational purposes.

The dataset includes:

- Student ID
- Student Name
- Gender
- Attendance
- Study Hours
- Mathematics Marks
- Science Marks
- English Marks

## Key Analytical Insights

- Total Students: 500
- Average Marks: 62.01
- Average Attendance: 76.24%
- Pass Percentage: 93.40%

These insights are based on the generated sample dataset.

## Future Enhancements

- Student performance prediction using Machine Learning
- More advanced visualizations
- Exportable PDF reports
- Improved dashboard filters

## Author

Computer Engineering Student

## License

This project is intended for educational and portfolio purposes.
