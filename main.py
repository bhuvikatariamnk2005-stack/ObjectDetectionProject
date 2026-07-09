from ultralytics import YOLO
import cv2

# Load the pre-trained YOLOv8 model
model = YOLO("yolov8n.pt")

# Open the webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()

while True:
    # Read a frame from the webcam
    ret, frame = cap.read()

    if not ret:
        break

    # Detect and track objects
    results = model.track(frame, persist=True)

    # Draw bounding boxes, labels, and tracking IDs
    annotated_frame = results[0].plot()

    # Display the output
    cv2.imshow("YOLO Object Detection and Tracking", annotated_frame)

    # Press 'q' to exit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()