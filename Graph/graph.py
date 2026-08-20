import numpy as np
import matplotlib.pyplot as plt
from numpy import savetxt
from numpy import loadtxt 


def graph():
    data=loadtxt('data.csv',delimiter=',')
    savetxt('data.csv',data,delimiter=',')  
    y=np.zeros((7), dtype=int)
    i=0
    while i<7:
        y[i]=i
        i=i+1  
    plt.rcParams["figure.figsize"] = [7.50, 3.50]
    plt.rcParams["figure.autolayout"] = True


    plt.plot(y, data , color ="green") 
    plt.xlabel("Days")
    plt.ylabel("Calories Burnt")
    plt.title("Workout Progress")
    plt.show()