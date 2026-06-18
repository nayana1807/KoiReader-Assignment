import cv2
import numpy as np
import xml.etree.ElementTree as ET

COLORS = {
    "forklift": (255, 0, 0),
    "Forklift": (255, 0, 0),

    "forklift_pole": (0, 255, 255),
    "Forklift_pole": (0, 255, 255),

    "forklift_teeth": (0, 0, 255),
    "Fork": (0, 0, 255),

    "pallet": (0, 255, 0),
    "Pallet": (0, 255, 0)
}

tree = ET.parse("annotations.xml")
root = tree.getroot()

cap = cv2.VideoCapture("input_video.mp4")

if not cap.isOpened():
    print("Video not opened")
    exit()

fps = cap.get(cv2.CAP_PROP_FPS)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

frame_data = {}

for track in root.findall("track"):

    label = track.get("label")

    for polygon in track.findall("polygon"):

        outside = polygon.get("outside")

        if outside == "1":
            continue

        frame_num = int(polygon.get("frame"))

        points_str = polygon.get("points")

        points = []

        for pair in points_str.split(";"):
            x, y = pair.split(",")

            points.append([
                int(float(x)),
                int(float(y))
            ])

        if frame_num not in frame_data:
            frame_data[frame_num] = []

        frame_data[frame_num].append({
            "label": label,
            "points": np.array(points, np.int32)
        })

cap = cv2.VideoCapture("input_video.mp4")

writer = cv2.VideoWriter(
    "output_video.mp4",
    cv2.VideoWriter_fourcc(*"mp4v"),
    fps,
    (width, height)
)

frame_number = 0

while True:

    ret, frame = cap.read()

    if not ret:
        break

    objects = frame_data.get(frame_number, [])

    row = "A"   # default value
    
    for obj in objects:

        label = obj["label"]
        points = obj["points"]

        if label in ["pallet", "Pallet"]:

            bottom_y = max(points[:, 1])

            if bottom_y >= 533:
                row = "A"
            elif bottom_y >= 465:
                row = "B"
            elif bottom_y >= 397:
                row = "C"
            else:
                row = "D"

        if label not in COLORS:
            continue

        color = COLORS[label]

        cv2.polylines(
            frame,
            [points],
            True,
            color,
            2
        )

        x, y, w, h = cv2.boundingRect(points)

        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            color,
            2
        )

    cv2.rectangle(
    frame,
    (10, 10),
    (450, 60),
    (0, 0, 0),
    -1
    )

    text = f"Forklift 1 Teeth Height: 5-{row}"

    cv2.putText(
        frame,
        text,
        (20, 45),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 255),
        2
    )

    writer.write(frame)

    frame_number += 1

cap.release()
writer.release()

print("Output video created successfully!")

