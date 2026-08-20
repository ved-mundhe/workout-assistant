import cv2
import mediapipe as mp
import numpy as np
import os
import sys 

sys.path.append('../')
from Angle import calculate_angle

mp_drawing = mp.solutions.drawing_utils
mp_pose = mp.solutions.pose




def lunges1(shared_state):

    
    global pose
        
    mp_drawing = mp.solutions.drawing_utils
    mp_pose = mp.solutions.pose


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
    ## Setup mediapipe instance
    with mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5) as pose:
        while cap.isOpened():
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
                left_hip = [landmarks[mp_pose.PoseLandmark.LEFT_HIP.value].x,landmarks[mp_pose.PoseLandmark.LEFT_HIP.value].y]
                left_knee = [landmarks[mp_pose.PoseLandmark.LEFT_KNEE.value].x,landmarks[mp_pose.PoseLandmark.LEFT_KNEE.value].y]
                left_ankle = [landmarks[mp_pose.PoseLandmark.LEFT_ankle.value].x,landmarks[mp_pose.PoseLandmark.LEFT_ANKLE.value].y]
                

                right_hip = [ landmarks[mp_pose.PoseLandmark.RIGHT_HIP.value].x, landmarks[mp_pose.PoseLandmark.RIGHT_HIP.value].y]
                right_knee = [  landmarks[mp_pose.PoseLandmark.RIGHT_KNEE.value].x, landmarks[mp_pose.PoseLandmark.RIGHT_KNEE.value].y]
                right_ankle = [  landmarks[mp_pose.PoseLandmark.RIGHT_ANKLE.value].x, landmarks[mp_pose.PoseLandmark.RIGHT_ANKLE.value].y]

                
                
                # Calculate angle
                angle1 = calculate_angle(left_hip, left_knee, left_ankle)
                angle2 = calculate_angle(right_hip, right_knee, right_ankle)
                
                # Visualize angle
                cv2.putText(image, str(angle1), 
                            tuple(np.multiply(left_knee, [640, 480]).astype(int)), 
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2, cv2.LINE_AA
                                    )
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
            #cam feed
            cv2.imshow('lunges(Legs workout)', image)

            if shared_state["shared_variable"] == 1:
                break
            if cv2.waitKey(10) & 0xFF == ord('q'):
                shared_state["shared_variable"] = 1
                break
    cap.release()
    cv2.destroyAllWindows()


    # today=date.today()
    # day=today.weekday()
    # data=loadtxt('data.csv',delimiter=',')
    # data[day]=data[day]+counter*10
    # savetxt('data.csv',data,delimiter=',')