# Final_ProjectECEGR2000
Final Project by Eva Rey and Aaron

In this project we created a simple memory game with four LEDs corresponding to four buttons. The program will randomly generate a color and the player must press the button in accordance to the color of the LED that flashed.  Each round will  add one more color, so each round will get harder and harder to remember the order in which the LEDs flashed. Each correct round played adds 200 points to the player's overall score. If the player cannot remember in 3 seconds or presses the wrong button, the game will be over, and the final score is displayed.

The libraries needed are gpiozero, time, random, and queue. 
from gpiozero import LED, Button, PWMOutputDevice
from time import sleep
from random import choice
from queue import Queue, Empty

Installation on Python 3.13.5:

git clone https://github.com/orchidstrate/Final_ProjectECEGR2000.git
cd Final_ProjectECEGR2000
python FinalProject.py
