import threading
from .Workout import chest1,chest2
from .voice import task5    

def pullups():
    global pose
    global cap
    shared_state = {
    "status": False,
    "shared_variable": 0,
    "status2": 0
    }
    
        # Create threads
    thread1 = threading.Thread(target=chest1, args=(shared_state,))
    thread2 = threading.Thread(target=task5, args=(shared_state,))
    
    
    # Start the threads
    thread1.start()
    thread2.start()
    
    
    thread1.join()
    thread2.join()
    
    print("Both tasks have finished.")
    
    
    

def inclined_DP():
    global pose
    global cap
    
    shared_state = {
    "status": False,
    "shared_variable": 0,
    "status2": 0
    }

    
        # Create threads
    thread1 = threading.Thread(target=chest1, args=(shared_state,))
    thread2 = threading.Thread(target=task5, args=(shared_state,))
    
    
    # Start the threads
    thread1.start()
    thread2.start()
    
    
    thread1.join()
    thread2.join()
    
    print("Both tasks have finished.")

