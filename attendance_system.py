import cv2
import csv
import os
from datetime import datetime

# Load trained model
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("trainer/trainer.yml")

# Face detector
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

# Load student names
student_names = {}

with open("students.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        student_names[row["ID"]] = row["Name"]

# Attendance file
attendance_file = "attendance/attendance.csv"

# Create file with header if not exists
if not os.path.exists(attendance_file):
    with open(attendance_file, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(
            ["ID", "Name", "Date", "Time"]
        )

# Load today's attendance
today_marked = set()

today = datetime.now().strftime("%Y-%m-%d")

try:
    with open(attendance_file, "r", newline="") as file:

        reader = csv.DictReader(file)

        for row in reader:

            if row["Date"] == today:

                today_marked.add(
                    row["ID"]
                )

except:
    pass

# Start camera
cam = cv2.VideoCapture(0)

print("Starting Attendance...")
print("Press ESC to Exit")

while True:

    ret, frame = cam.read()

    if not ret:
        break

    gray = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2GRAY
    )

    faces = face_cascade.detectMultiScale(
        gray,
        1.2,
        5
    )

    for (x, y, w, h) in faces:

        student_id, confidence = recognizer.predict(
            gray[y:y+h, x:x+w]
        )

        if confidence < 80:

            student_id = str(student_id)

            name = student_names.get(
                student_id,
                "Unknown"
            )

            cv2.rectangle(
                frame,
                (x, y),
                (x+w, y+h),
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                name,
                (x, y-10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

            if student_id not in today_marked:

                now = datetime.now()

                date = now.strftime(
                    "%Y-%m-%d"
                )

                time = now.strftime(
                    "%H:%M:%S"
                )

                with open(
                    attendance_file,
                    "a",
                    newline=""
                ) as file:

                    writer = csv.writer(file)

                    writer.writerow(
                        [
                            student_id,
                            name,
                            date,
                            time
                        ]
                    )

                today_marked.add(
                    student_id
                )

                print(
                    f"{name} Attendance Marked"
                )

        else:

            cv2.rectangle(
                frame,
                (x, y),
                (x+w, y+h),
                (0, 0, 255),
                2
            )

            cv2.putText(
                frame,
                "Unknown",
                (x, y-10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 0, 255),
                2
            )

    cv2.imshow(
        "Face Recognition Attendance",
        frame
    )

    if cv2.waitKey(1) == 27:
        break

cam.release()
cv2.destroyAllWindows()