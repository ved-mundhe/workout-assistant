import os
import sys 
sys.path.append('../')
from Audio import  speak,get_audio
from Arms import arm_curls,arm_hammer
from Chest import pullups,inclined_DP
from Legs import lunges
from Graph import graph



def task2():
    global cap,pose

    global shared_variable2
    global name
    global cap
    speak("may I know your name")
    name = get_audio()
    
    while True:
        choice = "5"
        options_message = "(1: Leg, 2: Chest and Back, 3: Arm)"
        speak(f"Which type of workout do you want to perform, {name}? {options_message}")
        workout = get_audio()
        if "leg workout" in workout:
            choice = "1"
        if "chest and back workout" in workout:
            choice = "2"
        if "arm workout" in workout:
            choice = "3"
        if "my progress" in workout:
            choice = "4"
        if "end the workout" in workout or "and the workout" in workout:
            choice = "0"
            shared_variable2 = 1
            
        menu_options = {
            '1': option1,
            '2': option2,
            '3': option3,
            '4': option4,
            '0': exit  
        }
        
        menu_options.get(choice, default)()
        if choice == '0':
            break



def option1():
    speak("You selected legs workout (Please confirm)")
    global cap
    a = get_audio()
    if "yes" in a:
        
            speak("Which types of Legs workout you want to perform")
            arm1 = get_audio()
            if "lunges" in arm1:
                lunges()
                while True:
                    speak("Do you want to continue with the legs workout")
                    state = get_audio()
                    if "end" in state:
                        return
                    if "no" in state:
                        return
                    if "yes" in state:
                        break
            if "exit" in arm1:
                return
    
    if "no" in a:
        return
    
    else:
        option1()
    

def option2():
    speak("You selected chest and back workout (Please confirm)")
    global cap
    a = get_audio()
    if "yes" in a:
        
            speak("Which types of  workout you want to perform")
            arm1 = get_audio()
            if "dumbbell press" in arm1:
                inclined_DP()
                while True:
                    speak("Do you want to continue with the chest and back workout")
                    state = get_audio()
                    if "end" in state:
                        return
                    if "no" in state:
                        return
                    if "yes" in state:
                        break
            if "pull ups" in arm1:
                pullups()
                while True:
                    speak("Do you want to continue with the chestand back workout")
                    state = get_audio()
                    if "end" in state:
                        return
                    if "no" in state:
                        return
                    if "yes" in state:
                        break
            if "exit" in arm1:
                return
    
    if "no" in a:
        return
    
    else:
        option2()





def option3():
    global cap
    speak("You selected arms workout (Please confirm)")
    a = get_audio()
    if "yes" in a:
        
            speak("We have 2 types of arms worout")
            speak("1) Arm curl")
            speak("2)Arm Hammer")
            speak("Which one you are performing")
            arm1 = get_audio()
            if "arm curl" in arm1:
                arm_curls()
                
                while True:
                    speak("Do you want to continue with the arms workout")
                    state = get_audio()
                    if "end" in state:
                        return
                    if "no" in state:
                        return
                    if "yes" in state:
                        break
            if "arm hammer" in arm1:
                arm_hammer()
                
                while True:
                    speak("Do you want to continue with the arms workout")
                    state = get_audio()
                    if "end" in state:
                        return
                    if "no" in state:
                        return
                    if "yes" in state:
                        break
            if "exit" in arm1:
                return
    
    if "no" in a:
        return
    
    else:
        option3()

def option4():
    speak("Here is your dalily progress")
    graph()


def default():
    speak("sorry i am unable to understand can repeate again")


