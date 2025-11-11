# --- Simulate a "Database" with Dictionaries ---
# In a real LMS, this data would come from a database (e.g., SQL, MongoDB)

students_db = {
    "john.doe": {
        "password": "password123", # In real life, store hashed passwords!
        "name": "John Doe",
        "class": "10A",
        "schedule": {
            "Monday": ["Math (9:00 AM)", "Science (10:00 AM)", "English (11:00 AM)"],
            "Tuesday": ["History (9:00 AM)", "Art (10:00 AM)"],
        },
        "assignments": [
            {"title": "Math Homework 1", "due_date": "2023-11-15", "status": "Pending"},
            {"title": "Science Project", "due_date": "2023-11-20", "status": "Submitted"},
        ],
        "attendance": {"Math": 90, "Science": 85, "English": 92},
        "notices": ["School holiday on Nov 10.", "Parent-Teacher meeting next week."],
        "results": {"Math": "A-", "Science": "B+", "English": "A"},
    },
    "jane.smith": {
        "password": "securepwd",
        "name": "Jane Smith",
        "class": "10B",
        "schedule": {
            "Monday": ["English (9:00 AM)", "Math (10:00 AM)"],
            "Tuesday": ["Science (9:00 AM)", "Music (10:00 AM)"],
        },
        "assignments": [
            {"title": "English Essay", "due_date": "2023-11-18", "status": "Pending"},
        ],
        "attendance": {"English": 95, "Math": 88, "Science": 91},
        "notices": ["Annual Sports Day announced!"],
        "results": {"English": "A", "Math": "B", "Science": "A-"},
    }
}

# --- Current Date Simulation (for "Today's Class") ---
import datetime

def get_current_day():
    # In a real app, this would get the actual current day.
    # For this example, let's just pick a day from our dummy data.
    # return datetime.datetime.now().strftime("%A") # e.g., "Monday"
    return "Monday" # Hardcoding for consistent example output

# --- Core LMS Functions ---

def login():
    """Handles user login and returns the student data if successful."""
    username = input("Enter your username: ")
    password = input("Enter your password: ")

    if username in students_db and students_db[username]["password"] == password:
        print(f"\nWelcome, {students_db[username]['name']}!\n")
        return students_db[username]
    else:
        print("Invalid username or password.")
        return None

def display_student_dashboard(student_data):
    """Displays key information for the logged-in student."""
    print("--- Your Dashboard ---")

    # Today's Schedule
    today = get_current_day()
    print(f"\n** Today's Schedule ({today}): **")
    if today in student_data["schedule"]:
        for class_item in student_data["schedule"][today]:
            print(f"- {class_item}")
    else:
        print("No classes scheduled for today.")

    # Upcoming Assignments
    print("\n** Upcoming Assignments: **")
    pending_assignments = [a for a in student_data["assignments"] if a["status"] == "Pending"]
    if pending_assignments:
        for assignment in pending_assignments:
            print(f"- {assignment['title']} (Due: {assignment['due_date']})")
    else:
        print("No pending assignments.")

    # Recent Notices
    print("\n** School Notices: **")
    if student_data["notices"]:
        for notice in student_data["notices"][:2]: # Show top 2 notices
            print(f"- {notice}")
    else:
        print("No new notices.")

    # Current Attendance Summary (Example for one subject)
    print("\n** Attendance Summary: **")
    for subject, percentage in student_data["attendance"].items():
        print(f"- {subject}: {percentage}%")

    # Latest Results (Example for one subject)
    print("\n** Latest Results: **")
    for subject, grade in student_data["results"].items():
        print(f"- {subject}: {grade}")

    print("\n----------------------")

# --- Main Application Flow ---
if __name__ == "__main__":
    logged_in_student = login()
    if logged_in_student:
        display_student_dashboard(logged_in_student)

        # Example of other actions (not implemented here, but you can imagine)
        print("\nWhat would you like to do next?")
        print("1. Upload Assignment (Not implemented in this snippet)")
        print("2. Request TC/Certificate (Not implemented in this snippet)")
        print("3. View All Notes (Not implemented in this snippet)")
        # ... and so on