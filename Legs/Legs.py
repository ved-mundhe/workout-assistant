import threading
from .Workout import lunges1
from .voice import task3  


def lunges():
    global pose
    global cap
    
    shared_state = {
    "status": False,
    "shared_variable": 0,
    "status2": 0
    }
    
    
    thread1 = threading.Thread(target=lunges1, args=(shared_state,))
    thread2 = threading.Thread(target=task3, args=(shared_state,))
    
    
    # Start the threads
    thread1.start()
    thread2.start()
    
    
    thread1.join()
    thread2.join()
    
    print("Both tasks have finished.")