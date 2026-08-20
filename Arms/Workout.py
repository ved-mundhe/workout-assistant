import cv2
import requests
import mediapipe as mp
import numpy as np
import time 
from datetime import date 
from numpy import savetxt
from numpy import loadtxt 
from datetime import datetime
import os
import sys 
sys.path.append('../')
from Angle import calculate_angle

mp_drawing = mp.solutions.drawing_utils
mp_pose = mp.solutions.pose

  

def arm2(shared_state ):

    global pose
    
    
    mp_drawing = mp.solutions.drawing_utils
    mp_pose = mp.solutions.pose
    start_time = datetime.now()

    cap = cv2.VideoCapture(0)
    pose = mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5)
        
    shared_state["status"] = True
    if not cap.isOpened():
        print("Error: Could not open camera.")
    else:
        print("Camera is opened successfully.")
    # Curl counter variables
    
    
    print("Start")
    
    ## Setup mediapipe instance
    error=0
    state = None
    counter = 0 
    stage = None
    with mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5) as pose:
        while cap.isOpened():
           # Capture a frame from the camera
            ret, frame = cap.read()  
            # Recolor image to RGB
            image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            image.flags.writeable = False  
            # Make detection
            results = pose.process(image)  
            # Recolor back to BGR
            image.flags.writeable = True
            image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)  
            # Extract landmarks
            try:
                landmarks = results.pose_landmarks.landmark
                
                # Get coordinates
                shoulder = [landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value].x,landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value].y]
                elbow = [landmarks[mp_pose.PoseLandmark.LEFT_ELBOW.value].x,landmarks[mp_pose.PoseLandmark.LEFT_ELBOW.value].y]
                wrist = [landmarks[mp_pose.PoseLandmark.LEFT_WRIST.value].x,landmarks[mp_pose.PoseLandmark.LEFT_WRIST.value].y]
                Hip = [landmarks[mp_pose.PoseLandmark.LEFT_HIP.value].x,landmarks[mp_pose.PoseLandmark.LEFT_HIP.value].y]
                
                # Calculate angle
                angle1 = calculate_angle(shoulder, elbow, wrist)
                angle2 = calculate_angle(elbow,shoulder,Hip ) 
                # Visualize angle
                cv2.putText(image, str(angle1), 
                               tuple(np.multiply(elbow, [640, 480]).astype(int)), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2, cv2.LINE_AA
                                    )
                cv2.putText(image, str(angle2), 
                               tuple(np.multiply(shoulder, [640, 480]).astype(int)), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2, cv2.LINE_AA
                                    )
                
                 
                   # print(counter)
                    
                    #error detector
                if angle2 < 30:
                    # Curl counter logic
                    if angle1 > 160:
                        stage = "down"
                    if angle1 < 30 and stage =='down':
                        stage="up"
                        counter +=1
                    state = "correct"
                if angle2 >30 and state == 'correct':
                    state = "wrong"
                    error +=1
                    shared_state["status2"] = 1
                    print(error)

                    
            except:
                pass  
            
                # Setup status box
            cv2.rectangle(image, (0,0), (225,73), (245,117,16), -1)
            
            # Rep data
            cv2.putText(image, 'REPS', (15,12), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,0,0), 1, cv2.LINE_AA)
            cv2.putText(image, str(counter), 
                        (10,60), 
                        cv2.FONT_HERSHEY_SIMPLEX, 2, (255,255,255), 2, cv2.LINE_AA)
            
            # Stage data
            cv2.putText(image, 'STAGE', (80,12), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,0,0), 1, cv2.LINE_AA)
            cv2.putText(image, stage, 
                        (80,60), 
                        cv2.FONT_HERSHEY_SIMPLEX, 2, (255,255,255), 2, cv2.LINE_AA)
            # Render detections
            mp_drawing.draw_landmarks(image, results.pose_landmarks, mp_pose.POSE_CONNECTIONS,
                                    mp_drawing.DrawingSpec(color=(245,117,66), thickness=2, circle_radius=2), 
                                    mp_drawing.DrawingSpec(color=(245,66,230), thickness=2, circle_radius=2) 
                                     )               
            
            cv2.imshow('MY ARM Feed for Arm Hammer Exercise', image)
                
            if shared_state["shared_variable"] == 1:
                end_time = datetime.now()
                Duration = (end_time - start_time).total_seconds() / 60                
                Body_Weight = 70  # Example body weight in kg
                url = "http://127.0.0.1:5000/add"
    
                Calories_Burned = 2.5 * Body_Weight * Duration
                workout = {
                "workout_name": "Arm_curl",
                "date_time": datetime.now().isoformat(),
                "duration": Duration,
                "reps": counter,
                "avg_spo2": 98,
                "avg_bp": "120/80",
                "avg_heart_rate": 85,
                "calories_burnt": Calories_Burned
                }

                response = requests.post(url, json=workout)
                break
            if cv2.waitKey(10) & 0xFF == ord('q'):
                shared_state ["shared_variable"] = 1
                end_time = datetime.now()
                Duration=(start_time - end_time).seconds()/60
                
                Body_Weight = 70  # Example body weight in kg
                url = "http://localhost:5000/add"
    
                Calories_Burned = 2.5 * Body_Weight * Duration
                workout = {
                "workout_name": "Arm_curl",
                "date_time": datetime.now(),
                "duration": Duration,
                "reps": counter,
                "avg_spo2": 98,
                "avg_bp": "120/80",
                "avg_heart_rate": 85,
                "calories_burnt": Calories_Burned
                }

                response = requests.post(url, json=workout)
                break
            
            
            
            
            
    today=date.today()
    day=today.weekday()
    data=loadtxt('data.csv',delimiter=',')
    data[day]=data[day]+counter*10
    savetxt('data.csv',data,delimiter=',')
             




 
def arm1(shared_state):

    global pose
    mp_drawing = mp.solutions.drawing_utils
    mp_pose = mp.solutions.pose
    start_time = datetime.now()

    cap = cv2.VideoCapture(0)
    pose = mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5)
        
    shared_state["status"] = True
    if not cap.isOpened():
        print("Error: Could not open camera.")
    else:
        print("Camera is opened successfully.")
    # Curl counter variables
    
    
    print("Start")
    
    ## Setup mediapipe instance
    error=0
    state = None
    counter = 0 
    stage = None
    with mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5) as pose:
        while cap.isOpened():
           # Capture a frame from the camera
            ret, frame = cap.read()  
            # Recolor image to RGB
            image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            image.flags.writeable = False  
            # Make detection
            results = pose.process(image)  
            # Recolor back to BGR
            image.flags.writeable = True
            image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)  
            # Extract landmarks
            try:
                landmarks = results.pose_landmarks.landmark
                
                # Get coordinates
                shoulder = [landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value].x,landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value].y]
                elbow = [landmarks[mp_pose.PoseLandmark.LEFT_ELBOW.value].x,landmarks[mp_pose.PoseLandmark.LEFT_ELBOW.value].y]
                wrist = [landmarks[mp_pose.PoseLandmark.LEFT_WRIST.value].x,landmarks[mp_pose.PoseLandmark.LEFT_WRIST.value].y]
                Hip = [landmarks[mp_pose.PoseLandmark.LEFT_HIP.value].x,landmarks[mp_pose.PoseLandmark.LEFT_HIP.value].y]
                
                # Calculate angle
                angle1 = calculate_angle(shoulder, elbow, wrist)
                angle2 = calculate_angle(elbow,shoulder,Hip ) 
                # Visualize angle
                cv2.putText(image, str(angle1), 
                               tuple(np.multiply(elbow, [640, 480]).astype(int)), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2, cv2.LINE_AA
                                    )
                cv2.putText(image, str(angle2), 
                               tuple(np.multiply(shoulder, [640, 480]).astype(int)), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2, cv2.LINE_AA
                                    )
                
                 
                   # print(counter)
                    
                    #error detector
                if angle2 < 30:
                    # Curl counter logic
                    if angle1 > 90:
                        stage = "down"
                    if angle1 < 20 and stage =='down':
                        stage="up"
                        counter +=1
                    state = "correct"
                if angle2 >30 and state == 'correct':
                    state = "wrong"
                    error +=1
                    shared_state["status2"] = 1
                    print(error)

                    
            except:
                pass  
            
                # Setup status box
            cv2.rectangle(image, (0,0), (225,73), (245,117,16), -1)
            
            # Rep data
            cv2.putText(image, 'REPS', (15,12), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,0,0), 1, cv2.LINE_AA)
            cv2.putText(image, str(counter), 
                        (10,60), 
                        cv2.FONT_HERSHEY_SIMPLEX, 2, (255,255,255), 2, cv2.LINE_AA)
            
            # Stage data
            cv2.putText(image, 'STAGE', (80,12), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,0,0), 1, cv2.LINE_AA)
            cv2.putText(image, stage, 
                        (80,60), 
                        cv2.FONT_HERSHEY_SIMPLEX, 2, (255,255,255), 2, cv2.LINE_AA)
            # Render detections
            mp_drawing.draw_landmarks(image, results.pose_landmarks, mp_pose.POSE_CONNECTIONS,
                                    mp_drawing.DrawingSpec(color=(245,117,66), thickness=2, circle_radius=2), 
                                    mp_drawing.DrawingSpec(color=(245,66,230), thickness=2, circle_radius=2) 
                                     )               
            
            cv2.imshow('MY ARM Feed for Arm Curls', image)
                
            if shared_state["shared_variable"] == 1:
                end_time = datetime.now()
                Duration=(start_time - end_time).seconds()/60
                
                Body_Weight = 70  # Example body weight in kg
                url = "http://localhost:5000/add"
    
                Calories_Burned = 2.5 * Body_Weight * Duration
                workout = {
                "workout_name": "Arm_curl",
                "date_time": datetime.now(),
                "duration": Duration,
                "reps": counter,
                "avg_spo2": 98,
                "avg_bp": "120/80",
                "avg_heart_rate": 85,
                "calories_burnt": Calories_Burned
                }

                response = requests.post(url, json=workout)
                break
            if cv2.waitKey(10) & 0xFF == ord('q'):
                shared_state["shared_variable"] = 1
                end_time = datetime.now()
                Duration=(start_time - end_time).seconds()/60
                
                Body_Weight = 70  # Example body weight in kg
                url = "http://localhost:5000/add"
    
                Calories_Burned = 2.5 * Body_Weight * Duration
                workout = {
                "workout_name": "Arm_curl",
                "date_time": datetime.now(),
                "duration": Duration,
                "reps": counter,
                "avg_spo2": 98,
                "avg_bp": "120/80",
                "avg_heart_rate": 85,
                "calories_burnt": Calories_Burned
                }

                response = requests.post(url, json=workout)
                break
            
            
            
    sys.path.append('../')
    today=date.today()
    day=today.weekday()
    data=loadtxt('data.csv',delimiter=',')
    data[day]=data[day]+counter*10
    savetxt('data.csv',data,delimiter=',')  








