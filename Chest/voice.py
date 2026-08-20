import numpy as np
import os
import sys 
sys.path.append('../')
from Audio import speak,get_audio




def task5(shared_state):
    global cap,pose
    print("Start")
    speak("Camera will be ready in 1 minute until then you can warm up")
    start = 0
    while True:

        if shared_state["status"]:
            print("Listening")
            text = get_audio()
            speak(text)
            
            if start==0:
                speak("Camera is ready now you can perform your exercise")
                start = 1

            if "end" in text or "stop" in text:
                print("Ok ending...........")
                shared_state["shared_variable"] = 1
                return

            if "repeatation" in text:
                while True:
                    print("I will repeat what you speak")
                    text = get_audio()
                    speak(text)

                    if "stop" in text:
                        print("Ok ending repetition........")
                        break  # This breaks out of the while loop.

        if not shared_state["status"]:
            print("Read")
            text = get_audio()
            
            if text != '':
                speak("Camera is getting ready. Please wait")
            print("Done")
            
            
        if shared_state["status2"]==1:
            speak("You are performing the exercise wrongly")
            speak ("don't move your arm backward when you raise it up")
            shared_state["status2"] = 0
        if shared_state["shared_variable"] == 1:
                # Place this break statement within an appropriate loop.
            break

