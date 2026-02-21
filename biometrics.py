import sqlite3
from datetime import datetime

# ================= DATABASE CONNECT =================
conn = sqlite3.connect("college_attendance.db")
cursor = conn.cursor()

# ================= CREATE TABLE =================
cursor.execute("""
CREATE TABLE IF NOT EXISTS attendance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    date TEXT,
    arrival_time TEXT,
    status TEXT
)
""")

print("=== Smart Attendance System (DB Version) ===")

college_time = datetime.strptime("10:10", "%H:%M")

name = input("Enter Student Name: ")
total_days = int(input("Enter Total Working Days: "))
present_days = 0

for i in range(total_days):
    print(f"\nDay {i+1}")
    arrival_input = input("Enter Arrival Time (HH:MM): ")
    arrival_time = datetime.strptime(arrival_input, "%H:%M")

    if arrival_time <= college_time:
        status = "Present"
        present_days += 1
        print(" Present")
    else:
        status = "Absent"
        print(" Absent (Late)")

    # Insert into database
    cursor.execute("""
    INSERT INTO attendance (name, date, arrival_time, status)
    VALUES (?, ?, ?, ?)
    """, (name, f"Day {i+1}", arrival_input, status))

    conn.commit()

# ================= CALCULATE 5% =================
attendance_percentage = (present_days / total_days) * 5

print("\nTotal Present Days:", present_days)
print("Attendance Percentage:", round(attendance_percentage, 2), "%")

if attendance_percentage >= 5:
    print("Eligible for Exam")
else:
    print(" Not Eligible (Below 5%)")

# ================= VIEW DATABASE RECORD =================
print("\n=== Attendance Records from Database ===")
cursor.execute("SELECT * FROM attendance WHERE name=?", (name,))
records = cursor.fetchall()

for record in records:
    print(record)

conn.close()