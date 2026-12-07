[README (12).md](https://github.com/user-attachments/files/35961564/README.12.md)
# 🏃 Personal Fitness Tracker

A Python command-line project for recording exercise sessions, checking fitness metrics, filtering activity records, generating summary reports, and viewing dashboard charts.

## ✨ Features

- **Log new activity** — save an activity type, duration, calories burned, and date.
- **View fitness metrics** — see total calories, average session duration, number of sessions, and total exercise time.
- **Filter activities** — search by activity type and/or a date range.
- **Generate report** — view overall totals and an activity-wise summary.
- **Show dashboard charts** — display four visualizations:
  - Total time spent on each activity (bar chart)
  - Calories burned over time (line graph)
  - Activity distribution (pie chart)
  - Duration and calories relationship (correlation heatmap)
- **View all activities** — display all saved records.

## 🧰 Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn

## 📁 Project Structure

```text
Personal_Fitness_Tracker/
├── fitness_tracker.py
├── requirements.txt
├── README.md
└── screenshots/
    ├── 01-log-activity-and-metrics.webp
    ├── 02-filter-and-summary-report.webp
    ├── 03-report-and-dashboard-menu.webp
    ├── 04-exit-message.png
    └── 05-dashboard-graphs.webp
```

## ⚙️ Installation

1. Install Python 3.
2. Open a terminal in the project folder.
3. Install the required libraries:

   ```bash
   pip install -r requirements.txt
   ```

## ▶️ How to Run

Run the program with:

```bash
python fitness_tracker.py
```

The program displays a menu. Enter the number for the operation you want:

| Option | Operation |
|---:|---|
| 1 | Log new activity |
| 2 | View fitness metrics |
| 3 | Filter activities |
| 4 | Generate report |
| 5 | Show dashboard charts |
| 6 | View all activities |
| 0 | Exit |

## 💾 Data Storage

The program reads and writes activity records in `fitness_activities.csv` in the same folder as the Python script. If this CSV file does not exist, the program creates it with sample activity records. New activities are saved to the CSV file, so they remain available the next time the program runs.

## 🖼️ Screenshots

### 1. Log an activity and view fitness metrics

![Activity logging and fitness metrics](screenshots/01-log-activity-and-metrics.webp)

### 2. Filter activities and generate a summary report

![Activity filtering and report](screenshots/02-filter-and-summary-report.webp)

### 3. Report details and dashboard menu

![Report details and dashboard menu](screenshots/03-report-and-dashboard-menu.webp)

### 4. Exit message

![Program exit message](screenshots/04-exit-message.png)

### 5. Dashboard graphs

![Personal Fitness Tracker dashboard graphs](screenshots/05-dashboard-graphs.webp)

## 📊 Dashboard Graphs

The dashboard combines four charts in one figure to help explore activity duration, calories burned, activity distribution, and the relationship between duration and calories.

## 📝 Notes

- Enter dates in `YYYY-MM-DD` format.
- Duration and calories must be positive numbers.
- The chart window appears after choosing option **5**.
- The CSV data file is created automatically when needed.

---

**Project:** Personal Fitness Tracker  
**Main file:** `fitness_tracker.py`
