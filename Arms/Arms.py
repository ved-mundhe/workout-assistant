import threading
import pygame
import pygame_menu
from .Workout import arm1,arm2
from .voice import task3    

def ask_weight(workout_function, shared_state):
    """Function to ask for user's weight before starting the workout and store it in shared_state."""
    
    def set_weight(value):
        global user_weight
        user_weight = value  # Save the entered weight
        shared_state["user_weight"] = user_weight  # Store the weight in shared_state
        print(f"User's weight is: {user_weight} kg")
    
    def proceed_to_workout():
        """Function to proceed to the selected workout after weight is entered."""
        print(f"Proceeding to workout with weight: {shared_state['user_weight']}")
        workout_function(shared_state)  # Start the workout function with the shared state

    # Initialize pygame surface
    surface = pygame.display.set_mode((600, 400))

    # Create menu to ask for weight input
    weight_menu = pygame_menu.Menu('Enter Your Weight', 600, 400)

    # Add a text input field for weight
    weight_menu.add.text_input('Enter Weight (kg):', default='', onchange=set_weight)
    weight_menu.add.button('Submit', proceed_to_workout)  # After submission, go to workout

    # Start the weight input menu
    weight_menu.mainloop(surface)



def arm_curls():
    shared_state = {
    "status": False,
    "shared_variable": 0,
    "status2": 0
    }

    ask_weight(arm1, shared_state)
    
        # Create threads
    thread1 = threading.Thread(target=arm1, args=(shared_state,))
    thread2 = threading.Thread(target=task3, args=(shared_state,))
    
    
    # Start the threads
    thread1.start()
    thread2.start()
    
    
    thread1.join()
    thread2.join()
    
    print("Both tasks have finished.")
    
    



def arm_hammer():

   
    shared_state = {
    "status": False,
    "shared_variable": 0,
    "status2": 0
    }
        # Create threads
    thread1 = threading.Thread(target=arm2, args=(shared_state,))
    thread2 = threading.Thread(target=task3, args=(shared_state,))
    
    
    # Start the threads
    thread1.start()
    thread2.start()
    
    
    thread1.join()
    thread2.join()
    
    print("Both tasks have finished.")