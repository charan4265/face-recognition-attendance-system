import cv2
import os
import csv

face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    'haarcascade_frontalface_default.xml'
)

student_id = input("Enter Student ID: ")
student_name = input("Enter Student Name: ")

file_exists = os.path.isfile("students.csv")

if not os.path.exists("students.csv"):
    with open("students.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Name"])

with open("students.csv", "a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([student_id, student_name])

path = os.path.join(
    "dataset",
    str(student_id)
)

os.makedirs(path, exist_ok=True)

cam = cv2.VideoCapture(0)

count = 0

print("\nLook at camera...")
print("Capturing Images...\n")

while True:

    ret, img = cam.read()

    gray = cv2.cvtColor(
        img,
        cv2.COLOR_BGR2GRAY
    )

    faces = face_detector.detectMultiScale(
        gray,
        1.3,
        5
    )

    for (x, y, w, h) in faces:

        cv2.rectangle(
            img,
            (x, y),
            (x+w, y+h),
            (255, 0, 0),
            2
        )

        count += 1

        cv2.imwrite(
            f"{path}/{count}.jpg",
            gray[y:y+h, x:x+w]
        )

        cv2.imshow(
            'Register Face',
            img
        )

    if cv2.waitKey(100) == 27:
        break

    elif count >= 50:
        break

cam.release()
cv2.destroyAllWindows()

print("Registration Successful")