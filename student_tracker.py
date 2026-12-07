import matplotlib.pyplot as plt

# Sample study sessions
sessions = [
    {"day": 1, "subject": "Python", "minutes": 45},
    {"day": 1, "subject": "Mathematics", "minutes": 60},
    {"day": 2, "subject": "Physics", "minutes": 50},
    {"day": 2, "subject": "Python", "minutes": 40},
    {"day": 3, "subject": "Mathematics", "minutes": 55},
    {"day": 3, "subject": "Physics", "minutes": 35},
    {"day": 4, "subject": "Python", "minutes": 70},
    {"day": 5, "subject": "Mathematics", "minutes": 45},
    {"day": 6, "subject": "Physics", "minutes": 60},
    {"day": 7, "subject": "Python", "minutes": 50}
]

days = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday"
}


# Add a new study session
def add_session():
    try:
        day = int(input("Enter day (1-7): "))

        if day not in days:
            print("Invalid day! Enter a number from 1 to 7.")
            return

        subject = input("Enter subject: ").strip()

        if not subject:
            print("Subject cannot be empty.")
            return

        minutes = int(input("Enter study time in minutes: "))

        if minutes <= 0:
            print("Minutes must be a positive number.")
            return

        sessions.append({
            "day": day,
            "subject": subject,
            "minutes": minutes
        })

        print("Study session added successfully!")

    except ValueError:
        print("Invalid input! Please enter numbers correctly.")


# Display all saved sessions
def view_sessions():
    if not sessions:
        print("No study sessions available.")
        return

    print("\n========== SAVED STUDY SESSIONS ==========")
    print(f"{'Day':<12}{'Subject':<20}{'Minutes'}")
    print("-" * 45)

    for session in sessions:
        print(
            f"{days[session['day']]:<12}"
            f"{session['subject']:<20}"
            f"{session['minutes']}"
        )


# Display weekly summary
def weekly_summary():
    total_minutes = sum(s["minutes"] for s in sessions)

    print("\n========== WEEKLY SUMMARY ==========")
    print(f"Total study time: {total_minutes} minutes")
    print(f"Total study hours: {total_minutes / 60:.2f} hours")
    print(f"Total sessions: {len(sessions)}")

    print("\nStudy time by day:")

    for day in days:
        daily_total = sum(
            s["minutes"] for s in sessions
            if s["day"] == day
        )
        print(f"{days[day]:<12}: {daily_total} minutes")

    print("\nStudy time by subject:")

    subjects = set(s["subject"] for s in sessions)

    for subject in sorted(subjects):
        subject_total = sum(
            s["minutes"] for s in sessions
            if s["subject"] == subject
        )
        print(f"{subject:<15}: {subject_total} minutes")


# Display charts
def display_charts():
    if not sessions:
        print("No data available to display charts.")
        return

    # Calculate daily study time
    daily_totals = [
        sum(s["minutes"] for s in sessions if s["day"] == day)
        for day in days
    ]

    # Calculate subject-wise study time
    subjects = sorted(set(s["subject"] for s in sessions))

    subject_totals = [
        sum(s["minutes"] for s in sessions
            if s["subject"] == subject)
        for subject in subjects
    ]

    plt.figure(figsize=(10, 5))

    # Bar chart for daily study time
    plt.subplot(1, 2, 1)
    plt.bar(list(days.values()), daily_totals)
    plt.title("Daily Study Time")
    plt.xlabel("Days")
    plt.ylabel("Minutes")
    plt.xticks(rotation=45)

    # Pie chart for subject-wise study time
    plt.subplot(1, 2, 2)
    plt.pie(
        subject_totals,
        labels=subjects,
        autopct="%1.1f%%",
        startangle=90
    )
    plt.title("Subject-wise Study Time")

    plt.tight_layout()
    plt.show()


# Main menu
def main():
    while True:
        print("\n================================")
        print("       STUDY TIME TRACKER")
        print("================================")
        print("1. Add Study Session")
        print("2. View All Sessions")
        print("3. Weekly Study Summary")
        print("4. Display Charts")
        print("5. Exit")
        print("================================")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_session()

        elif choice == "2":
            view_sessions()

        elif choice == "3":
            weekly_summary()

        elif choice == "4":
            display_charts()

        elif choice == "5":
            print("Thank you for using Study Time Tracker!")
            break

        else:
            print("Invalid choice! Please select between 1 and 5.")


if __name__ == "__main__":
    main()