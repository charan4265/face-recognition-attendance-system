import cv2
import os
import numpy as np
from PIL import Image

dataset_path = "dataset"

recognizer = cv2.face.LBPHFaceRecognizer_create()

faces = []
ids = []

for person_id in os.listdir(dataset_path):

    person_folder = os.path.join(
        dataset_path,
        person_id
    )

    if not os.path.isdir(person_folder):
        continue

    for image_name in os.listdir(person_folder):

        image_path = os.path.join(
            person_folder,
            image_name
        )

        gray_image = Image.open(
            image_path
        ).convert('L')

        image_np = np.array(
            gray_image,
            'uint8'
        )

        faces.append(image_np)

        ids.append(
            int(person_id)
        )

print("Training Started...")

recognizer.train(
    faces,
    np.array(ids)
)

recognizer.save(
    "trainer/trainer.yml"
)

print("Training Completed Successfully")