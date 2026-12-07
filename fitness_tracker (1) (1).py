"""
Personal Fitness Tracker Dashboard
Requirements: pandas, numpy, matplotlib, seaborn
Run: python fitness_tracker.py
"""


import numpy as np
import pandas as pd


DATA_FILE = Path(__file__).with_name("fitness_activities.csv")
REQUIRED_COLUMNS = ["Date", "Activity Type", "Duration (Minutes)", "Calories Burned"]


class FitnessTracker:
    def __init__(self, filename=DATA_FILE):
        self.filename = Path(filename)
        self.data = self._load_data()

    def _load_data(self):
        """Load, clean, and validate the CSV dataset."""
        if not self.filename.exists():
            sample = pd.DataFrame([
                ["2026-11-25", "Running", 30, 280],
                ["2026-11-26", "Yoga", 45, 150],
                ["2026-11-27", "Cycling", 40, 320],
                ["2026-11-28", "Running", 25, 240],
                ["2026-11-29", "Walking", 35, 130],
                ["2026-11-30", "Cycling", 50, 390],
                ["2026-12-01", "Yoga", 30, 110],
                ["2026-12-02", "Running", 40, 370],
                ["2026-12-03", "Walking", 45, 175],
                ["2026-12-04", "Cycling", 35, 290],
            ], columns=REQUIRED_COLUMNS)
            sample.to_csv(self.filename, index=False)

        df = pd.read_csv(self.filename)
        missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
        if missing:
            raise ValueError(f"CSV is missing required columns: {missing}")

        df = df[REQUIRED_COLUMNS].copy()
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
        df["Activity Type"] = df["Activity Type"].astype(str).str.strip().str.title()
        df["Duration (Minutes)"] = pd.to_numeric(
            df["Duration (Minutes)"], errors="coerce"
        )
        df["Calories Burned"] = pd.to_numeric(df["Calories Burned"], errors="coerce")
        df = df.dropna(subset=REQUIRED_COLUMNS)
        df = df[
            (df["Activity Type"] != "")
            & (df["Duration (Minutes)"] > 0)
            & (df["Calories Burned"] > 0)
        ]
        df["Duration (Minutes)"] = df["Duration (Minutes)"].astype(float)
        df["Calories Burned"] = df["Calories Burned"].astype(float)
        return df.sort_values("Date").reset_index(drop=True)

    def log_activity(self, activity_type, duration, calories, date=None):
        """Validate and add a new activity to the dataset."""
        activity_type = str(activity_type).strip().title()
        if not activity_type:
            raise ValueError("Activity type cannot be empty.")
        try:
            duration = float(duration)
            calories = float(calories)
        except (TypeError, ValueError):
            raise ValueError("Duration and calories must be numbers.")
        if duration <= 0 or calories <= 0:
            raise ValueError("Duration and calories must be positive numbers.")

        if date is None or str(date).strip() == "":
            activity_date = pd.Timestamp.today().normalize()
        else:
            activity_date = pd.to_datetime(date, errors="coerce")
            if pd.isna(activity_date):
                raise ValueError("Date must use YYYY-MM-DD format.")

        new_row = pd.DataFrame([{
            "Date": activity_date,
            "Activity Type": activity_type,
            "Duration (Minutes)": duration,
            "Calories Burned": calories,
        }])
        self.data = pd.concat([self.data, new_row], ignore_index=True)
        self.data = self.data.sort_values("Date").reset_index(drop=True)
        self.data.to_csv(self.filename, index=False, date_format="%Y-%m-%d")
        print("Activity saved successfully.")

    def calculate_metrics(self):
        """Calculate total calories, average duration, and activity frequency."""
        if self.data.empty:
            return {
                "total_calories": 0,
                "average_duration": 0,
                "activity_frequency": 0,
                "total_duration": 0,
            }

        return {
            "total_calories": float(np.sum(self.data["Calories Burned"])),
            "average_duration": float(np.mean(self.data["Duration (Minutes)"])),
            "activity_frequency": int(len(self.data)),
            "total_duration": float(np.sum(self.data["Duration (Minutes)"])),
        }

    def filter_activities(self, condition=None, start_date=None, end_date=None):
        """Filter activities by type and/or inclusive date range."""
        result = self.data.copy()
        if condition:
            result = result[
                result["Activity Type"].str.contains(str(condition), case=False, na=False)
            ]
        if start_date:
            start = pd.to_datetime(start_date, errors="coerce")
            if pd.isna(start):
                raise ValueError("Start date must use YYYY-MM-DD format.")
            result = result[result["Date"] >= start]
        if end_date:
            end = pd.to_datetime(end_date, errors="coerce")
            if pd.isna(end):
                raise ValueError("End date must use YYYY-MM-DD format.")
            result = result[result["Date"] <= end]
        return result.reset_index(drop=True)

    def generate_report(self):
        """Print a summary report and useful Pandas group statistics."""
        if self.data.empty:
            print("\nNo activity records available.")
            return

        metrics = self.calculate_metrics()
        print("\n========== FITNESS SUMMARY REPORT ==========")
        print(f"Total activities       : {metrics['activity_frequency']}")
        print(f"Total calories burned  : {metrics['total_calories']:.1f} kcal")
        print(f"Average duration       : {metrics['average_duration']:.1f} minutes")
        print(f"Total exercise time    : {metrics['total_duration']:.1f} minutes")
        print("\nActivity-wise summary:")
        summary = self.data.groupby("Activity Type").agg(
            Sessions=("Activity Type", "count"),
            Total_Minutes=("Duration (Minutes)", "sum"),
            Total_Calories=("Calories Burned", "sum"),
            Average_Calories=("Calories Burned", "mean"),
        ).round(1)
        print(summary.to_string())

        daily = self.data.groupby(self.data["Date"].dt.date)["Calories Burned"].sum()
        print(f"\nAverage daily calories: {np.mean(daily):.1f} kcal")
        if len(daily) >= 2 and daily.iloc[0] != 0:
            improvement = ((daily.iloc[-1] - daily.iloc[0]) / daily.iloc[0]) * 100
            print(f"First-to-last recorded day calorie change: {improvement:.1f}%")
        print("=============================================\n")

    def show_visualizations(self):
        """Display bar, line, pie, and correlation heatmap charts."""
        if self.data.empty:
            print("No data available to visualize.")
            return

        sns.set_theme(style="whitegrid")
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        fig.suptitle("Personal Fitness Tracker Dashboard", fontsize=16, fontweight="bold")

        # 1. Bar chart: total time spent on each activity type
        duration_by_type = self.data.groupby("Activity Type")["Duration (Minutes)"].sum()
        axes[0, 0].bar(duration_by_type.index, duration_by_type.values)
        axes[0, 0].set_title("Time Spent on Each Activity")
        axes[0, 0].set_xlabel("Activity Type")
        axes[0, 0].set_ylabel("Total Duration (Minutes)")
        axes[0, 0].tick_params(axis="x", rotation=20)

        # 2. Line graph: calories burned over time
        daily_calories = self.data.groupby("Date")["Calories Burned"].sum().sort_index()
        axes[0, 1].plot(daily_calories.index, daily_calories.values, marker="o")
        axes[0, 1].set_title("Calories Burned Over Time")
        axes[0, 1].set_xlabel("Date")
        axes[0, 1].set_ylabel("Calories Burned (kcal)")
        axes[0, 1].tick_params(axis="x", rotation=35)

        # 3. Pie chart: percentage distribution of activity sessions
        activity_counts = self.data["Activity Type"].value_counts()
        axes[1, 0].pie(
            activity_counts.values,
            labels=activity_counts.index,
            autopct="%1.1f%%",
            startangle=90
        )
        axes[1, 0].set_title("Activity Distribution (%)")

        # 4. Heatmap: relationship between duration and calories
        correlation = self.data[["Duration (Minutes)", "Calories Burned"]].corr()
        sns.heatmap(correlation, annot=True, cmap="coolwarm", vmin=-1, vmax=1,
                    ax=axes[1, 1], fmt=".2f")
        axes[1, 1].set_title("Duration and Calories Correlation")

        plt.tight_layout(rect=[0, 0, 1, 0.96])
        plt.show()


def get_positive_number(prompt):
    """Read a positive numeric value from the keyboard."""
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            print("Please enter a value greater than zero.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    try:
        tracker = FitnessTracker()
    except (ValueError, OSError) as error:
        print(f"Could not load dataset: {error}")
        return

    while True:
        print("\n========== PERSONAL FITNESS TRACKER ==========")
        print("1. Log new activity")
        print("2. View fitness metrics")
        print("3. Filter activities")
        print("4. Generate report")
        print("5. Show dashboard charts")
        print("6. View all activities")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                activity = input("Activity type (Running/Yoga/Cycling/Walking): ")
                duration = get_positive_number("Duration in minutes: ")
                calories = get_positive_number("Calories burned: ")
                date = input("Date (YYYY-MM-DD, press Enter for today): ").strip()
                tracker.log_activity(activity, duration, calories, date or None)

            elif choice == "2":
                metrics = tracker.calculate_metrics()
                print("\n--- FITNESS METRICS ---")
                print(f"Total calories burned : {metrics['total_calories']:.1f} kcal")
                print(f"Average duration      : {metrics['average_duration']:.1f} minutes")
                print(f"Activity frequency    : {metrics['activity_frequency']} sessions")
                print(f"Total exercise time   : {metrics['total_duration']:.1f} minutes")

            elif choice == "3":
                activity = input("Activity type to search (Enter for all): ").strip() or None
                start = input("Start date YYYY-MM-DD (Enter to skip): ").strip() or None
                end = input("End date YYYY-MM-DD (Enter to skip): ").strip() or None
                filtered = tracker.filter_activities(activity, start, end)
                print("\nFiltered activities:")
                print(filtered.to_string(index=False) if not filtered.empty else "No matching records.")

            elif choice == "4":
                tracker.generate_report()

            elif choice == "5":
                tracker.show_visualizations()

            elif choice == "6":
                print("\nAll activities:")
                print(tracker.data.to_string(index=False) if not tracker.data.empty else "No records.")

            elif choice == "0":
                print("Thank you for using Personal Fitness Tracker!")
                break

            else:
                print("Invalid choice. Please select 0 to 6.")

        except (ValueError, OSError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
