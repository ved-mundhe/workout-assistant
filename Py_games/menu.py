import os
import sys 
import cv2
import pygame
import pygame_menu

from pygame.locals import *


sys.path.append('../')
from Audio import speak,get_audio
from Arms import arm_curls,arm_hammer
from Chest import pullups,inclined_DP
from Legs import lunges
from Graph import graph


def pygame_task2():
    global cap,pose
    #main menu
    pygame.init()
    surface=pygame.display.set_mode((600,400))

    #custom theme
    mytheme=pygame_menu.Theme(background_color=(255,255,0,100),
                title_background_color=(0, 255, 0),
                title_font_shadow=True,
                widget_padding=10
                )


    #menu options
    menu=pygame_menu.Menu('Workout Assistant',400,300,theme=pygame_menu.themes.THEME_BLUE)
    menu.add.button('Leg Workout',pygame_option1)#option 1
    menu.add.button('Chest and Back workout',pygame_option2)#option 2
    menu.add.button('Arm Workout',pygame_option3)#option 3
    menu.add.button('Progress',graph)#option 3 
    menu.add.button('Quit',pygame_menu.events.EXIT)
    
    menu.mainloop(surface)
    


def pygame_option1():
    global cap,pose
    #main menu
    pygame.init()
    surface=pygame.display.set_mode((600,400))

    #custom theme
    mytheme=pygame_menu.Theme(background_color=(255,255,0,100),
                title_background_color=(0, 255, 0),
                title_font_shadow=True,
                widget_padding=10
                )


    #menu options
    menu=pygame_menu.Menu('Leg Workout',400,300,theme=pygame_menu.themes.THEME_BLUE)
    menu.add.button('Lunges',lunges)
    menu.add.button('Quit',pygame_task2)
    
    menu.mainloop(surface)
    
    
    
    
def pygame_option2():
    global cap,pose
    #main menu
    pygame.init()
    surface=pygame.display.set_mode((600,400))

    #custom theme
    mytheme=pygame_menu.Theme(background_color=(255,255,0,100),
                title_background_color=(0, 255, 0),
                title_font_shadow=True,
                widget_padding=10
                )


    #menu options
    menu=pygame_menu.Menu('Chest and Back Workout',400,300,theme=pygame_menu.themes.THEME_BLUE)
    menu.add.button('Dumbbell Press',inclined_DP)
    menu.add.button('Pull Ups',pullups)
    menu.add.button('Quit',pygame_task2)
    
    menu.mainloop(surface)
    
    
    
    
def pygame_option3():
    global cap,pose
    #main menu
    pygame.init()
    surface=pygame.display.set_mode((600,400))

    #custom theme
    mytheme=pygame_menu.Theme(background_color=(255,255,0,100),
                title_background_color=(0, 255, 0),
                title_font_shadow=True,
                widget_padding=10
                )


    #menu options
    menu=pygame_menu.Menu('Arm Workout',400,300,theme=pygame_menu.themes.THEME_BLUE)
    menu.add.button('Arm Curl',arm_curls)
    menu.add.button('Arm Hammer',arm_hammer)
    menu.add.button('Exit',pygame_task2)

    
    menu.mainloop(surface)