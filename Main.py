import cv2
import mediapipe as mp
import numpy as np
import threading
from numpy import savetxt
from Audio import speak,get_audio
from Angle import calculate_angle
from Py_games import pygame_task2
from Py_games import pygame_option1,pygame_option2,pygame_option3
from Menu import task2


def main():
    print("A")
    calories=np.zeros((7), dtype=int)
    savetxt('data.csv',calories,delimiter=',')
    speak("Hello ! Welcome to the EDI project presented by group CS_TY-86")
    focus = 0
    while True:
        speak("Do you want to go with voice commands or menu based commands")
        
        command = get_audio()
        
        if "voice" in command:
            focus=1
            break
        if "menu" in command:
            focus=2
            break
        
    
            
    # Create threads
    if focus==1:
        thread2= threading.Thread(target=task2)
    if focus==2:
        thread2 = threading.Thread(target=pygame_task2)

    # Start the threads
    thread2.start()

    # Wait for the threads to finish
    thread2.join()


    print("Both tasks have finished.")

    speak("do you want to end the exercise or perform exercise with diffrent command")
    while True:
        
        command = get_audio()
        if "end" in command:
            return 0
            
        
        speak("Do you want to go with voice commands or menu based commands")
        command = get_audio()
        if "voice" in command:
            focus=1
            break
        if "menu" in command:
            focus=2
            break
            
       
    if focus==1:
        thread2= threading.Thread(target=task2)
    if focus==2:
        thread2 = threading.Thread(target=pygame_task2)

    # Start the threads
    thread2.start()

    # Wait for the threads to finish
    thread2.join()





if __name__ == '__main__':
    main()