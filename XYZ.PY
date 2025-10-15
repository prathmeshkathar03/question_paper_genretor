from deepface import DeepFace
import cv2

# Step 1: Play video & capture webcam
video = cv2.VideoCapture("movie.mp4")
webcam = cv2.VideoCapture(0)

emotions_timeline = []

while video.isOpened():
    ret, frame = video.read()
    ret_webcam, face = webcam.read()
    
    if not ret or not ret_webcam:
        break
    
    # Step 2: Analyze emotion from webcam frame
    result = DeepFace.analyze(face, actions=['emotion'], enforce_detection=False)
    dominant_emotion = result[0]['dominant_emotion']
    
    emotions_timeline.append(dominant_emotion)

# Step 3: Summarize results
print("Emotion Timeline:", emotions_timeline)
